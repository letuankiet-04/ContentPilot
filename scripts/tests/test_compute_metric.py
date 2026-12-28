"""Synthetic fixtures only. No study results."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd

from scripts.compute_metric import evaluate, holm, main, paired_test, per_channel_scores


class Metrics(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame(dict(
            channel_id=["a", "a", "a", "b"], video_id=list("1234"),
            label=[1, 0, 1, 0], pred_ml=[1, 1, 1, 0],
            h_maj=[0, 0, 0, 0], h_last=[1, 0, 1, 1],
            score_ml=[.9, .6, .6, .3]))
        self.full = pd.concat([self.df.assign(split=s) for s in ("seen", "unseen")])

    def test_hand(self):
        sc, tests = evaluate(self.full)
        a, b = sc.loc[("seen", "a")], sc.loc[("seen", "b")]
        self.assertAlmostEqual(a.acc_pred_ml, 2/3)
        self.assertAlmostEqual(a.f1_pred_ml, .8)
        self.assertAlmostEqual(a.auc_ml, .75)
        self.assertTrue(np.isnan(b.f1_pred_ml) and np.isnan(b.auc_ml))
        self.assertEqual(b.acc_h_0, 1)
        self.assertEqual(len(tests), 6)
        self.assertEqual(tests.p_holm.notna().sum(), 2)
        self.assertAlmostEqual(tests.iloc[0].median_diff, 1/6)

    def test_signed(self):
        for sign in [1, -1]:
            data = pd.DataFrame({"a": np.arange(1,7) * sign / 10, "b": 0})
            res = paired_test(data, "a", "b")
            self.assertEqual(res["p"], 2/64)
            self.assertEqual(res["r_rb"], sign)

    def test_ties(self):
        df = pd.DataFrame({"a":[.1,.3,0,0],"b":[0,.2,.1,0]})
        res = paired_test(df, "a", "b")
        self.assertAlmostEqual(res["r_rb"], 1/3)
        self.assertEqual(res["W"], 2)
        self.assertEqual(res["n_nonzero"], 3)

    def test_zero(self):
        res = paired_test(pd.DataFrame({"a":[.2],"b":[.2]}), "a", "b")
        self.assertEqual(res["p"], 1)
        self.assertTrue(np.isnan(res["r_rb"]))

    def test_normal(self):
        res = paired_test(pd.DataFrame({"a":[1]*30,"b":[0]*30}), "a", "b")
        self.assertLess(res["p"], .001)

    def test_holm(self):
        self.assertEqual(holm(dict(a=.03,b=.01,c=.04)),dict(a=.06,b=.03,c=.06))
        with self.assertRaises(ValueError):
            holm({"bad":np.nan})

    def test_bad_inputs(self):
        for col, bad in [("pred_ml",np.nan),("channel_id",""),("score_ml",np.inf),
                         ("video_id","dup"),("label",2),("split","seen"),("h_0",1)]:
            with self.subTest(col=col), self.assertRaises(ValueError):
                evaluate(self.full.assign(**{col:bad}))

    def test_optional(self):
        data = self.df.rename(columns={"h_last":"pred_h"}).drop(columns="score_ml")
        self.assertNotIn("auc_ml", per_channel_scores(data))

    def test_cli(self):
        with tempfile.TemporaryDirectory() as root:
            src, dst = Path(root)/"test.csv", Path(root)/"out"
            self.full.to_csv(src, index=False)
            with patch("sys.argv", ["compute_metric.py", str(src), str(dst)]):
                main()
                self.assertEqual(len(pd.read_csv(dst/"channels.csv")), 4)
                self.assertEqual(len(pd.read_csv(dst/"comparisons.csv")), 6)
                summary = pd.read_csv(dst/"summary.csv")
                self.assertEqual(summary.auc_ml_count.tolist(), [1, 1])
                self.assertAlmostEqual(summary.acc_pred_ml_mean.iloc[0], 5/6)
                with self.assertRaises(FileExistsError):
                    main()

    def test_pipeline(self):
        from scripts.labels_and_heuristics import add_heuristics, add_labels

        videos = pd.DataFrame({"channel_id": ["A"] * 8, "video_id": range(8),
                               "upload_date": range(8), "view_count": [10,20,30,40,50,35,60,5]})
        predicted = add_heuristics(add_labels(videos, 5), 5)
        self.assertEqual(predicted.label.dropna().tolist(), [1, 1, 0])
        predicted = add_heuristics(add_labels(videos, 2), 2)
        ok = predicted.groupby("channel_id")["label"].transform(
            lambda s: s.shift().rolling(2).count()).eq(2)
        selected = predicted[ok].assign(pred_ml=0)
        self.assertEqual(len(selected), 4)
        full = pd.concat([selected.assign(split=s) for s in ("seen","unseen")])
        channels, _ = evaluate(full)
        self.assertEqual(channels.n_videos.tolist(), [4, 4])

    def test_holm_family(self):
        # The four secondary comparisons do not change primary adjusted p-values.
        x = pd.DataFrame({"channel_id": range(6), "video_id": range(6),
                          "label": 1, "pred_ml": 1, "h_maj": 0, "h_last": 0})
        _, results = evaluate(pd.concat([x.assign(split=s) for s in ("seen", "unseen")]))
        self.assertEqual(results.p_holm.dropna().tolist(), [.0625, .0625])
