"""Unit tests for scripts/labels_and_heuristics.py (synthetic fixtures only)."""
import unittest

import numpy as np
import pandas as pd

from scripts.compute_metric import evaluate
from scripts.labels_and_heuristics import (
    add_heuristics,
    add_labels,
    flag_same_day_uploads,
)


def make_channel(channel_id: str, views, start: str = "2018-01-01") -> pd.DataFrame:
    n = len(views)
    return pd.DataFrame(
        {
            "channel_id": [channel_id] * n,
            "video_id": [f"{channel_id}-{i:02d}" for i in range(n)],
            "upload_date": pd.date_range(start, periods=n, freq="7D"),
            "view_count": views,
        }
    )


class LabelsAndHeuristicsTests(unittest.TestCase):
    def test_readme_three_hand_cases_k5(self):
        # scripts/README.md hand check: views = 10, 20, 30, 40, 50, 35, 60, 5
        df = make_channel("X", [10, 20, 30, 40, 50, 35, 60, 5])
        out = add_labels(df, k=5)
        self.assertTrue(out["label"].iloc[:5].isna().all())
        self.assertEqual(out["ref_median"].iloc[5:].tolist(), [30.0, 35.0, 40.0])
        self.assertEqual(out["label"].iloc[5:].tolist(), [1.0, 1.0, 0.0])

    def test_strict_greater_than_median(self):
        # Equal to median must yield label = 0 (strict inequality >)
        df = make_channel("A", [100] * 11)
        out = add_labels(df, k=10)
        self.assertEqual(out["ref_median"].iloc[10], 100.0)
        self.assertEqual(out["label"].iloc[10], 0.0)

    def test_full_history_window_requires_2k_prior_videos(self):
        # For k = 10, earliest video with complete k prior labels is index 20 (21st video)
        views = [100 + i * 10 for i in range(25)]
        df = make_channel("A", views)
        out = add_heuristics(add_labels(df, k=10), k=10)
        self.assertTrue(out["label"].iloc[:10].isna().all())
        self.assertTrue(out["label"].iloc[10:].notna().all())
        self.assertTrue(out["h_maj"].iloc[:20].isna().all())
        self.assertTrue(out["h_maj"].iloc[20:].notna().all())
        self.assertTrue(out["h_0"].iloc[:20].isna().all())
        self.assertTrue((out["h_0"].iloc[20:] == 0.0).all())
        # Strictly increasing views -> all labels 1 -> h_maj = 1, h_last = 1
        self.assertTrue((out["h_maj"].iloc[20:] == 1.0).all())
        self.assertTrue((out["h_last"].iloc[20:] == 1.0).all())

    def test_h_maj_exact_half_threshold(self):
        # Build explicit label history for k=4: [1, 0, 1, 0] -> 2/4 = 50% -> h_maj = 1; [0, 1, 0, 0] -> 1/4 -> 0
        df = pd.DataFrame(
            {
                "channel_id": ["C"] * 6,
                "video_id": [f"C-{i}" for i in range(6)],
                "upload_date": pd.date_range("2018-01-01", periods=6, freq="7D"),
                "label": [1.0, 0.0, 1.0, 0.0, 0.0, 1.0],
            }
        )
        out = add_heuristics(df, k=4)
        self.assertTrue(out["h_maj"].iloc[:4].isna().all())
        self.assertEqual(out["h_maj"].iloc[4], 1.0)  # prior 4: [1, 0, 1, 0] -> 2 >= 2
        self.assertEqual(out["h_maj"].iloc[5], 0.0)  # prior 4: [0, 1, 0, 0] -> 1 < 2
        self.assertEqual(out["h_last"].iloc[4], 0.0)
        self.assertEqual(out["h_last"].iloc[5], 0.0)

    def test_no_leakage_across_channels_and_unsorted_input(self):
        a = make_channel("A", [100] * 12)
        b = make_channel("B", [1000 + i for i in range(12)])
        shuffled = pd.concat([b, a], ignore_index=True).sample(frac=1.0, random_state=42)
        out = add_heuristics(add_labels(shuffled, k=5), k=5)
        out_a = out[out["channel_id"] == "A"]
        out_b = out[out["channel_id"] == "B"]
        # Channel A must stay 0.0, never contaminated by B's 1000+ views
        self.assertTrue((out_a["label"].iloc[5:] == 0.0).all())
        self.assertTrue((out_a["h_maj"].iloc[10:] == 0.0).all())
        # Channel B strictly increasing -> 1.0
        self.assertTrue((out_b["label"].iloc[5:] == 1.0).all())
        self.assertTrue((out_b["h_maj"].iloc[10:] == 1.0).all())

    def test_invalid_views_do_not_produce_bogus_zero_label(self):
        # Missing, negative, or infinite target/history views must yield NaN, never 0.0
        views = [10, 20, 30, 40, 50, np.nan, 60, -5, np.inf, 70, 80, 90]
        df = make_channel("Z", views)
        out = add_labels(df, k=5)
        self.assertTrue(np.isnan(out["label"].iloc[5]))  # NaN target
        self.assertTrue(np.isnan(out["label"].iloc[6]))  # Window contains NaN at idx 5
        self.assertTrue(np.isnan(out["label"].iloc[7]))  # Negative target
        self.assertTrue(np.isnan(out["label"].iloc[8]))  # Infinite target

    def test_same_day_flag_and_validation_errors(self):
        df = make_channel("A", [10, 20, 30])
        df.loc[1, "upload_date"] = df.loc[0, "upload_date"]
        flags = flag_same_day_uploads(df)
        self.assertEqual(flags.tolist(), [True, True, False])
        with self.assertRaises(ValueError):
            add_labels(df, k=0)
        with self.assertRaises(ValueError):
            add_labels(df.drop(columns=["view_count"]), k=5)

    def test_integrates_cleanly_with_compute_metric_evaluate(self):
        # Verify output columns satisfy scripts/compute_metric.evaluate contract
        frames = []
        for idx, split in enumerate(["seen", "seen", "unseen", "unseen"]):
            ch = make_channel(f"CH{idx}", [100 + (i % 4) * 50 + idx for i in range(26)])
            labeled = add_heuristics(add_labels(ch, k=10), k=10).dropna(subset=["label", "h_maj", "h_last", "h_0"])
            labeled["split"] = split
            labeled["pred_ml"] = labeled["label"].astype(int)
            labeled["score_ml"] = labeled["label"] * 0.8 + 0.1
            frames.append(labeled)
        pred_df = pd.concat(frames, ignore_index=True)
        channels, tests = evaluate(pred_df)
        self.assertEqual(len(channels), 4)
        self.assertEqual(len(tests), 6)
        self.assertTrue((channels["acc_pred_ml"] == 1.0).all())


if __name__ == "__main__":
    unittest.main()
