"""Synthetic fixtures only. No research observations."""
import unittest

import pandas as pd

from scripts.mini_pilot import targets, audit, split_data


def fixture(i=0, size=21):
    return pd.DataFrame(dict(channel_id=str(i), video_id=[f"{i}-{j}" for j in range(size)],
                             upload_date=pd.date_range("2018-11-15", periods=size),
                             duration=30, view_count=range(size), ok=True, order=i))


class Pilot(unittest.TestCase):
    def test_full_history_and_strict_median(self):
        d = fixture()
        d["view_count"] = 100
        self.assertTrue(targets(d.iloc[:-1]).empty)
        v = targets(d)
        self.assertEqual(v.index.tolist(), [20])
        self.assertEqual(v.label.item(), 0)
        audit(d, v)
        with self.assertRaises(ValueError):
            audit(d, v.assign(h_maj=1))

    def test_bad_history(self):
        for col, value in [("ok", False), ("video_id", "0-0"),
                           ("upload_date", pd.Timestamp("2018-11-15")), ("view_count", -1)]:
            with self.subTest(col=col):
                d = fixture()
                d.loc[1, col] = value
                self.assertTrue(targets(d).empty)

    def test_disjoint_channels(self):
        d = pd.concat([fixture(i, 65) for i in range(10)], ignore_index=True)
        train, test = split_data(d)
        self.assertLess(train.upload_date.max(), test.upload_date.min())
        self.assertEqual(set(train.channel_id), set("01234"))
        self.assertEqual(set(test[test.split == "unseen"].channel_id), set("56789"))
        self.assertFalse(set(train.video_id) & set(test.video_id))
