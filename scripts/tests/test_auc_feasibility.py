"""Synthetic checks for the G3 feasibility calculations."""
import unittest

import duckdb
import pandas as pd

from scripts.auc_feasibility import counts, phases, plan, power
from scripts.auc_targets import extract


class Feasibility(unittest.TestCase):
    def test_snapshot_history_before_eligibility(self):
        db = duckdb.connect()
        try:
            db.execute("""CREATE TABLE videos AS SELECT 1 cid, i::VARCHAR vid,
                DATE '2018-01-01'+i::INT day_id, true good, DATE '2019-10-29' crawl,
                true title_ok, i<>20 tags_ok, IF(i=21, 11, 10) view_count
                FROM range(100) t(i);
                CREATE TABLE channels AS SELECT 1 cid, 'abc' channel;
                CREATE TABLE weeks AS SELECT 1 cid, DATE '2018-01-08' wk, true ok
                UNION ALL SELECT 1, DATE '2018-01-15', true;
                CREATE TABLE dup(vid VARCHAR);
                CREATE TABLE targets(channel VARCHAR, day_id DATE, y BOOLEAN NOT NULL, tags_ok BOOLEAN)""")
            extract(db, 1)
            self.assertEqual(db.execute("SELECT y,tags_ok FROM targets ORDER BY day_id LIMIT 2").fetchall(),
                             [(False, False), (True, True)])
        finally:
            db.close()

    def test_calendar_boundaries(self):
        df = pd.DataFrame({"day_id": pd.to_datetime(["2018-09-30", "2018-10-01",
                                                     "2018-12-31", "2019-01-01"])})
        self.assertEqual(list(phases(df, "calendar")), [0, 1, 1, 2])

    def test_single_class_denominator(self):
        df = pd.DataFrame([(c, i, y) for c in range(3) for i in range(50)
                           for y in [c if c < 2 else i % 2]], columns=["channel", "day_id", "y"])
        row = counts(df, "within", "both")[1]
        self.assertEqual([row[k] for k in ("enough", "test_zero", "test_one", "auc_valid",
                                          "test_videos")], [3, 1, 1, 1, 10])

    def test_minimum_n(self):
        for k in (20, 30, 40):
            row = plan(4000, k, .15, .05)
            self.assertGreaterEqual(row["joint_lower"], .80)
            self.assertLess(power(row["required_n"]-k, k, .15, .05), .90)
            self.assertAlmostEqual(row["null_one"], .025)
        self.assertFalse(plan(4000, 20, .20, .10)["feasible"])
