"""Synthetic G3 checks only."""
import unittest

import numpy as np
import pandas as pd

from scripts.auc_evaluation import auc, evaluate, interval, select
from scripts.auc_power import simulate


def fixture():
    rows = []
    for phase in ("validation", "test"):
        for split in ("seen", "unseen"):
            for channel in range(3):
                for seed in range(5):
                    for i in range(2):
                        y = i if channel < 2 else 0
                        rows.append([phase, split, f"{phase}-{channel}", f"{phase}-{channel}-{i}",
                                     seed, channel, y, y if phase == "validation" else 1-y,
                                     1-y if phase == "validation" else y, .5, 1-y])
    return pd.DataFrame(rows, columns="phase split channel_id video_id seed fold label p1 p2 r1 r2".split())


class TestAUC(unittest.TestCase):
    def test_tied_ranks(self):
        self.assertEqual(auc(np.array([0, 1, 0, 1]), [0, .5, .5, 1]), .875)
        self.assertTrue(np.isnan(auc(np.array([0, 0]), [0, 1])))

    def test_validation_lock_and_denominator(self):
        _, result = evaluate(fixture(), 100)
        self.assertTrue(result.model.eq("p1").all() and result.rule.eq("r1").all())
        self.assertTrue(result.n_valid.eq(2).all() and result.n_total.eq(3).all())
        self.assertTrue(result.delta.eq(-.5).all())
        self.assertFalse(result.meets_split.any())
        with self.assertRaises(ValueError):
            select(fixture())

    def test_invalid_input(self):
        df = fixture()
        for bad in (df.iloc[1:], df.assign(video_id="x"), df.assign(label=2),
                    df.assign(p1=np.inf), df.assign(r1=df.seed)):
            with self.assertRaises(ValueError):
                evaluate(bad)

    def test_paired_resampling(self):
        np.testing.assert_allclose(interval([.1]*3), [.1, .1])
        np.testing.assert_allclose(interval([-.1, .1]), [-.1, .1])

    def test_unseen_overlap(self):
        df = fixture()
        df["channel_id"] = df.fold
        with self.assertRaisesRegex(ValueError, "disjoint"):
            evaluate(df)

    def test_both_regimes_and_margin(self):
        df = fixture()
        df["p1"] = df.label
        _, result = evaluate(df)
        self.assertTrue(result.meets_split.all())
        self.assertTrue(result.low.eq(.5).all())
        self.assertTrue(result.fold_low.eq(.5).all())

    def test_power(self):
        a = simulate(100, reps=100, draws=99)
        self.assertEqual(a, simulate(100, reps=100, draws=99))
        self.assertLessEqual(a["margin_both"], a["positive_both"])
        self.assertLessEqual(a["positive_both"], a["positive_one"])
