"""Synthetic data only. No YouNiverse records."""
import unittest

import duckdb
import pandas as pd
from scripts.filter_v2 import count_bucket, check_counts


class V2Windows(unittest.TestCase):
    def test_week_history_age_and_ties(self):
        db = duckdb.connect()
        try:
            db.execute("""CREATE TABLE videos AS
                SELECT 1 AS cid, i::VARCHAR AS vid, DATE '2018-01-01'+i::INT AS day_id,
                       true AS good, DATE '2018-07-21' AS crawl,
                       true AS title_ok, false AS tags_ok
                FROM range(100) t(i)""")
            db.execute("CREATE TABLE dup(vid VARCHAR)")
            db.execute("CREATE TABLE weeks AS SELECT 1 AS cid, DATE '2018-01-08' AS wk, true AS ok")

            def counts():
                return {(lag, step): (channels, videos) for lag, step, channels, videos
                        in count_bucket(db, 1, False)}

            result = counts()
            self.assertEqual(result[7, "1"], (1, 7))
            self.assertEqual(result[7, "4"], (1, 1))
            self.assertEqual(result[0, "3"], (0, 0))
            self.assertEqual(result[7, "5_both"], (0, 0))
            self.assertEqual(result[7, "5_title"], (1, 1))
            db.execute("INSERT INTO dup VALUES ('0')")
            self.assertEqual(counts()[7, "4"], (0, 0))
            db.execute("DELETE FROM dup")
            db.execute("UPDATE videos SET day_id=DATE '2018-01-02' WHERE vid='0'")
            self.assertEqual(counts()[7, "4"], (0, 0))
            db.execute("UPDATE videos SET good=false WHERE vid='7'")
            self.assertEqual(counts()[7, "3"], (0, 0))
        finally:
            db.close()

    def test_text_counts_and_lags(self):
        data = [[lag, step, n, v] for lag in (0, 7) for step, n, v in [
            ("0", 136470, 72924794), ("1", 12, 20), ("2", 11, 17),
            ("3", 9, 14), ("4", 8, 11), ("5_both", 5, 6),
            ("5_title", 6, 8), ("5_either", 7, 10)]]
        frame = pd.DataFrame(data, columns=["lag_days", "step", "channels", "videos"])
        check_counts(frame, False)
        with self.assertRaises(ValueError):
            check_counts(frame.iloc[1:], False)
        frame.loc[frame.step == "5_both", "videos"] = 10
        with self.assertRaises(ValueError):
            check_counts(frame, False)
