"""G3: paired channel ROC-AUC on locked validation and test predictions."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata, t

SCORES = ["p1", "p2", "r1", "r2"]
KEY = ["phase", "split", "channel_id", "video_id"]


def auc(y, scores):
    pos = y == 1
    n = pos.sum()
    if n == 0 or n == len(y):
        return np.nan
    return (rankdata(scores)[pos].sum() - n*(n+1)/2) / (n*(len(y)-n))


def channel_scores(df):
    required = KEY + ["label", "seed", "fold"] + SCORES
    if df[required].isna().any().any() or df.duplicated(KEY + ["seed"]).any():
        raise ValueError("Missing values or duplicate predictions")
    if not df.label.isin([0, 1]).all() or not np.isfinite(df[SCORES].to_numpy(float)).all():
        raise ValueError("Expected binary labels and finite scores")
    if set(df.phase) != {"validation", "test"} or set(df.split) != {"seen", "unseen"}:
        raise ValueError("Invalid phases or regimes")
    if df.groupby("video_id")[["label", "phase", "channel_id"]].nunique().gt(1).any().any():
        raise ValueError("Conflicting labels, channel or validation/test overlap")
    held = df[df.split == "unseen"]
    if held.groupby("channel_id").phase.nunique().gt(1).any():
        raise ValueError("Unseen validation and test channels must be disjoint")
    if df.seed.nunique() != 5 or not df.groupby(KEY).size().eq(5).all():
        raise ValueError("Expected five common seeds for every target")
    if df.groupby(KEY)[["r1", "r2"]].nunique().gt(1).any().any():
        raise ValueError("Rules must be fixed across seeds")
    if df.groupby(KEY[:3]).fold.nunique().gt(1).any():
        raise ValueError("Ambiguous channel fold")
    rows = []
    for key, g in df.groupby(KEY[:3]):
        row = dict(zip(KEY[:3], key))
        row.update(fold=g.fold.iloc[0], n_video=len(g)//5, n_pos=int(g.label.sum()//5))
        for col in SCORES:
            row[col] = np.median([auc(s.label.to_numpy(), s[col].to_numpy(float))
                                  for _, s in g.groupby("seed")])
        rows.append(row)
    return pd.DataFrame(rows)


def select(validation):
    if set(validation.phase) != {"validation"}:
        raise ValueError("Selection requires validation only")
    scores = validation.groupby("split")[SCORES].mean()
    if len(scores) != 2 or scores.isna().any().any():
        raise ValueError("Both validation regimes require two-class channels")
    means = scores.mean()
    return means[["p1", "p2"]].idxmax(), means[["r1", "r2"]].idxmax()


def interval(d, draws=10000, seed=20261231):
    d = np.asarray(d, float)
    if len(d) < 2 or not np.isfinite(d).all():
        raise ValueError("Need at least two valid paired channels")
    rng = np.random.default_rng(seed)
    samples = [rng.choice(d, size=(min(250, draws-i), len(d))).mean(axis=1)
               for i in range(0, draws, 250)]
    return np.quantile(np.concatenate(samples), [.025, .975])


def evaluate(df, draws=10000):
    channels = channel_scores(df)
    model, rule = select(channels[channels.phase == "validation"])
    rows = []
    for regime in ("seen", "unseen"):
        test = channels[(channels.phase == "test") & (channels.split == regime)]
        d = (test[model] - test[rule]).dropna()
        lo, hi = interval(d, draws)
        sums = (d - d.mean()).groupby(test.loc[d.index, "fold"]).sum()
        k = len(sums)
        radius = (t.ppf(.975, k-1)*np.linalg.norm(sums)*np.sqrt(k/(k-1))/len(d)
                  if k > 1 else np.nan)
        rows.append(dict(split=regime, model=model, rule=rule, n_total=len(test),
                         n_valid=len(d), n_ties=int(d.eq(0).sum()), n_folds=k,
                         auc_model=test[model].mean(), auc_rule=test[rule].mean(),
                         delta=d.mean(), median_delta=d.median(), low=lo, high=hi,
                         fold_low=d.mean()-radius, fold_high=d.mean()+radius,
                         meets_split=bool(round(d.mean(), 12) >= .03 and lo > 0)))
    return channels, pd.DataFrame(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    data = pd.read_csv(args.input, dtype={key: str for key in KEY + ["seed", "fold"]})
    details, summary = evaluate(data)
    args.out.mkdir(parents=True, exist_ok=False)
    details.to_csv(args.out / "channels.csv", index=False)
    summary.to_csv(args.out / "auc.csv", index=False)
