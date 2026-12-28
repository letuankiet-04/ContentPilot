"""Paired channel evaluation on held-out predictions. See scripts/README.md."""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata, wilcoxon

RULES = ("h_maj", "h_last", "h_0")


def per_channel_scores(df: pd.DataFrame, pred_cols=("pred_ml", "pred_h")):
    if df.empty or df["channel_id"].isna().any() or df["channel_id"].astype(str).str.strip().eq("").any():
        raise ValueError("Expected non-empty rows with channel_id")
    for col in ("label", *pred_cols):
        if not df[col].isin([0, 1]).all():
            raise ValueError(f"{col} must be binary and complete")
    group = df["channel_id"]
    y = df["label"]
    n = y.groupby(group, observed=True).size()
    pos = y.eq(1).groupby(group, observed=True).sum()
    out = {"n_videos": n, "n_positive": pos}
    for col in pred_cols:
        pred = df[col]
        out[f"acc_{col}"] = pred.eq(y).groupby(group, observed=True).mean()
        tp = (pred.eq(1) & y.eq(1)).groupby(group, observed=True).sum()
        denom = pos + pred.eq(1).groupby(group, observed=True).sum()
        out[f"f1_{col}"] = 2 * tp / denom.where(denom > 0)
    if "score_ml" in df:
        score = pd.to_numeric(df["score_ml"], errors="raise")
        if score.isna().any() or not np.isfinite(score).all():
            raise ValueError("Expected finite score_ml")
        ranks = score.groupby(group, observed=True).rank(method="average")
        # Mann-Whitney form of ROC-AUC, ties count half.
        u = ranks.where(y.eq(1), 0).groupby(group, observed=True).sum() - pos * (pos + 1) / 2
        pairs = pos * (n - pos)
        out["auc_ml"] = u / pairs.where(pairs > 0)
    return pd.DataFrame(out)


def rank_biserial_paired(diff):
    d = np.asarray(diff, dtype=float)
    d = d[d != 0]
    if not d.size:
        return np.nan
    ranks = rankdata(abs(d))
    return float(np.sign(d) @ ranks / ranks.sum())


def paired_test(scores, a="acc_pred_ml", b="acc_pred_h"):
    if scores.empty or not scores.index.is_unique:
        raise ValueError("One row per channel required")
    diff = np.round(scores[a].to_numpy(float) - scores[b].to_numpy(float), 12)
    if not np.isfinite(diff).all():
        raise ValueError("Missing paired score")
    d = diff[diff != 0]
    # Exact sign flips for small samples, including tied absolute ranks.
    if not d.size:
        method, w, p = "all_equal", 0.0, 1.0
    elif d.size <= 16:
        method = "exact_signs"
        ranks = rankdata(abs(d))
        w = min(ranks[d > 0].sum(), ranks[d < 0].sum())
        sums = np.zeros(1)
        for rank in ranks:
            sums = np.concatenate([sums, sums + rank])
        p = min(1.0, 2 * np.mean(sums <= w))
    else:
        method = "normal"
        w, p = wilcoxon(d, alternative="two-sided", method="approx", correction=False)
    return dict(n_channels=len(diff), n_nonzero=len(d), median_diff=float(np.median(diff)),
                W=float(w), p=float(p), r_rb=rank_biserial_paired(diff), method=method)


def holm(pvals):
    if any(not np.isfinite(p) or not 0 <= p <= 1 for p in pvals.values()):
        raise ValueError("Invalid p-value")
    adj, running = {}, 0.0
    for i, (key, p) in enumerate(sorted(pvals.items(), key=lambda item: item[1])):
        running = max(running, min(1.0, (len(pvals) - i) * p))
        adj[key] = running
    return adj


def evaluate(df):
    required = {"split", "channel_id", "video_id", "label", "pred_ml", "h_maj", "h_last"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    if set(df["split"]) != {"seen", "unseen"}:
        raise ValueError("Expected both seen and unseen test predictions")
    if (df["video_id"].isna().any() or df["video_id"].astype(str).str.strip().eq("").any()
            or df.duplicated(["split", "video_id"]).any()):
        raise ValueError("Missing video_id or duplicate video within split")
    if "h_0" in df and not df["h_0"].isin([0]).all():
        raise ValueError("h_0 must be zero")
    frames, tests = {}, {}
    for split, part in df.groupby("split", observed=True):
        scores = per_channel_scores(part.assign(h_0=0), ("pred_ml", *RULES))
        frames[split] = scores
        for rule in RULES:
            tests[split, rule] = paired_test(scores, "acc_pred_ml", "acc_" + rule)
    # Proposal §3 fixes two primary tests. Other rules are descriptive.
    primary = holm({k: t["p"] for k, t in tests.items() if k[1] == "h_maj"})
    rows = []
    for (split, rule), t in tests.items():
        key = split, rule
        rows.append(dict(split=split, rule=rule, primary=key in primary,
                         p_holm=primary.get(key, np.nan), **t))
    return pd.concat(frames, names=["split", "channel_id"]), pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    df = pd.read_csv(args.predictions, dtype={"channel_id": str, "video_id": str})
    channels, tests = evaluate(df)
    args.output.mkdir(parents=True, exist_ok=False)
    channels.to_csv(args.output / "channels.csv")
    summary = channels.groupby(level="split").agg(["count", "mean", "median"])
    summary.columns = [f"{name}_{stat}" for name, stat in summary.columns]
    summary.to_csv(args.output / "summary.csv")
    tests.to_csv(args.output / "comparisons.csv", index=False)


if __name__ == "__main__":
    main()
