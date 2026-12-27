"""Tính metric theo kênh và kiểm định ghép cặp (proposal §4, §6).

Đầu vào: DataFrame dự đoán, mỗi dòng một video thuộc tập test:
    channel_id, label (0/1), pred_ml (0/1), pred_h (0/1)
Bước:
  1. Gộp theo kênh: accuracy (và F1 lớp 1) của ML và của heuristic cho TỪNG kênh
     (video cùng kênh không độc lập — RBL-3 §6 "dữ liệu cụm").
  2. Wilcoxon signed-rank ghép cặp theo kênh, hai phía (H0: chênh lệch median = 0).
  3. Effect size: rank-biserial r ghép cặp (matched-pairs rank-biserial).
  4. Nhiều phép thử (kênh đã thấy + kênh chưa thấy): hiệu chỉnh Holm.

Người phụ trách: Vũ Tiến Đơn (MS). Bản nháp 27/12/2026; chạy trên dữ liệu thật sau mini-pilot.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import rankdata, wilcoxon


def per_channel_scores(df: pd.DataFrame, pred_cols=("pred_ml", "pred_h")) -> pd.DataFrame:
    out = {}
    for c in pred_cols:
        acc = (df[c] == df["label"]).groupby(df["channel_id"]).mean()
        tp = ((df[c] == 1) & (df["label"] == 1)).groupby(df["channel_id"]).sum()
        fp = ((df[c] == 1) & (df["label"] == 0)).groupby(df["channel_id"]).sum()
        fn = ((df[c] == 0) & (df["label"] == 1)).groupby(df["channel_id"]).sum()
        denom = 2 * tp + fp + fn
        f1 = (2 * tp / denom.replace(0, np.nan))
        out[f"acc_{c}"] = acc
        out[f"f1_{c}"] = f1
    out["n_videos"] = df.groupby("channel_id").size()
    return pd.DataFrame(out)


def rank_biserial_paired(diff: np.ndarray) -> float:
    """Matched-pairs rank-biserial r = (T+ - T-) / (T+ + T-), bỏ chênh lệch 0."""
    d = diff[diff != 0]
    if d.size == 0:
        return 0.0
    r = rankdata(np.abs(d))
    tp, tn = r[d > 0].sum(), r[d < 0].sum()
    return float((tp - tn) / (tp + tn))


def paired_test(scores: pd.DataFrame, a: str = "acc_pred_ml", b: str = "acc_pred_h") -> dict:
    diff = (scores[a] - scores[b]).dropna().to_numpy()
    res = wilcoxon(diff, alternative="two-sided", zero_method="wilcox")
    return {
        "n_channels": int(diff.size),
        "median_diff": float(np.median(diff)),
        "W": float(res.statistic),
        "p": float(res.pvalue),
        "r_rb": rank_biserial_paired(diff),
    }


def holm(pvals: dict) -> dict:
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m, adj, running = len(items), {}, 0.0
    for i, (k, p) in enumerate(items):
        running = max(running, min(1.0, (m - i) * p))
        adj[k] = running
    return adj


if __name__ == "__main__":
    # Kiểm thử trên dữ liệu giả: ML đúng hơn heuristic khoảng 5 điểm phần trăm.
    rng = np.random.default_rng(20261227)
    rows = []
    for ch in range(200):
        n = rng.integers(20, 60)
        y = rng.integers(0, 2, n)
        ml = np.where(rng.random(n) < 0.65, y, 1 - y)
        h = np.where(rng.random(n) < 0.60, y, 1 - y)
        rows += [(ch, int(a), int(b), int(c)) for a, b, c in zip(y, ml, h)]
    df = pd.DataFrame(rows, columns=["channel_id", "label", "pred_ml", "pred_h"])
    sc = per_channel_scores(df)
    t = paired_test(sc)
    print("Dữ liệu giả:", t)
    print("Holm:", holm({"unseen": t["p"], "seen": 0.03}))
