"""Retrospective YouNiverse feasibility pilot. Run from the repository root."""
import argparse
from pathlib import Path
from statistics import median

import lightgbm as lgb
import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc

if __package__:
    from .compute_metric import evaluate
    from .labels_and_heuristics import add_labels, add_heuristics
else:
    from compute_metric import evaluate
    from labels_and_heuristics import add_labels, add_heuristics

ROOT = Path(__file__).resolve().parents[1]
BASE = pd.Timestamp("2016-12-26")
SEED = 20261228
FEATURES = ["duration", "gap", "day"]


def read_sample(raw):
    channels = pd.Index(pd.read_csv(raw / "df_channels_en.tsv.gz", sep="\t",
                                    usecols=["channel"]).channel)
    if not channels.is_unique or channels.hasnans:
        raise ValueError("Invalid channel index")
    weeks = np.zeros((len(channels), 136), dtype=np.uint8)
    for part in pd.read_csv(raw / "df_timeseries_en.tsv.gz", sep="\t",
                            usecols=["channel", "datetime", "subs"], chunksize=500000):
        dates = pd.to_datetime(part.datetime).dt.round("D")
        week = (dates - BASE).dt.days // 7
        valid = week.between(0, 135) & part.subs.notna()
        ix = channels.get_indexer(part.channel[valid])
        j = week[valid].to_numpy()
        if (ix < 0).any() or dates[valid].dt.day_of_week.ne(0).any():
            raise ValueError("Invalid weekly key")
        if weeks[ix, j].any() or pd.Index(ix * 136 + j).has_duplicates:
            raise ValueError("Duplicate weekly key")
        weeks[ix, j] = 1 + part.subs[valid].between(10000, 100000).astype(int)
    pool = channels[(weeks == 2).sum(axis=1) >= 40]
    ids = pd.Index(pool.to_series().sample(300, random_state=SEED))
    print("Eligible pool:", len(pool), flush=True)
    batches = []
    with pa.memory_map(str(raw / "yt_metadata_helper.feather"), "r") as file:
        reader = pa.ipc.open_file(file)
        for i in range(reader.num_record_batches):
            batch = reader.get_batch(i).select(
                ["channel_id", "display_id", "duration", "upload_date", "view_count"])
            sample = batch.filter(pc.is_in(batch["channel_id"], value_set=pa.array(ids)))
            if len(sample):
                batches.append(sample.to_pandas())
    df = pd.concat(batches, ignore_index=True).rename(columns={"display_id": "video_id"})
    df = df[df.upload_date.between("2017-01-01", "2019-07-31")].copy()
    j = (df.upload_date - BASE).dt.days // 7
    df["ok"] = weeks[channels.get_indexer(df.channel_id), j] == 2
    df["order"] = ids.get_indexer(df.channel_id)
    print("Candidate rows / in range:", len(df), df.ok.sum())
    return df


def targets(df):
    d = add_heuristics(add_labels(df, k=10), k=10)
    d["bad"] = (d.duplicated(["channel_id", "upload_date"], keep=False)
                | d.video_id.duplicated(keep=False) | d.video_id.isna()
                | ~d.ok | ~d.view_count.ge(0) | ~np.isfinite(d.view_count))
    groups = d.groupby("channel_id")
    d["gap"] = groups.upload_date.diff().dt.days
    d["day"] = d.upload_date.dt.day_of_week
    clean = groups.bad.transform(lambda x: x.rolling(21).sum()).eq(0)
    return d[clean & d.duration.gt(0)].copy()


def audit(history, chosen):
    # Independent check of the rolling calculations for every target.
    for channel, rows in chosen.groupby("channel_id"):
        h = history[history.channel_id == channel].sort_values("upload_date")
        for row in rows.itertuples():
            prior = h[h.upload_date < row.upload_date].tail(20)
            if len(prior) != 20 or not prior.ok.all() or not prior.upload_date.is_unique:
                raise ValueError("Invalid history")
            views = prior.view_count.tolist() + [row.view_count]
            y = [int(views[i] > median(views[i-10:i])) for i in range(10, 21)]
            if (row.label, row.h_last, row.h_maj) != (y[-1], y[-2], int(sum(y[:-1]) >= 5)):
                raise ValueError(f"Label or rule mismatch: {row.video_id}")


def split_data(df):
    v = targets(df)
    v["late"] = v.upload_date.ge("2019-01-01")
    counts = v.groupby(["order", "late"]).size().unstack(fill_value=0)
    eligible = counts[(counts[False] >= 20) & (counts[True] >= 10)]
    ids = eligible.index[:10]
    if len(ids) != 10:
        raise ValueError("Need ten eligible channels")
    print("Eligible channels / selected positions:", len(eligible), ids.tolist())
    v = v[v.order.isin(ids)].copy()
    v["split"] = np.where(v.order.isin(ids[:5]), "seen", "unseen")
    train = v[(~v.late) & (v.split == "seen")]
    test = v[v.late].copy()
    used = pd.concat([train, test])
    if (not used.video_id.is_unique or train.upload_date.max() >= test.upload_date.min()
            or set(train.channel_id) != set(test.channel_id[test.split == "seen"])
            or set(train.channel_id).intersection(test.channel_id[test.split == "unseen"])):
        raise ValueError("Overlapping or inconsistent split")
    audit(df, used)
    print("Audited training / testing rows:", len(train), len(test))
    return train, test


def run(train, test):
    channels, tests, summary = [], [], []
    for seed in range(SEED, SEED + 5):
        params = dict(objective="binary", num_leaves=7, learning_rate=.05, seed=seed,
                      bagging_fraction=.8, bagging_freq=1, num_threads=1, verbosity=-1)
        model = lgb.train(params, lgb.Dataset(train[FEATURES], label=train.label),
                          num_boost_round=50)
        pred = test.copy()
        pred["score_ml"] = model.predict(test[FEATURES], num_threads=1)
        pred["pred_ml"] = (pred.score_ml >= .5).astype(int)
        scores, comparisons = evaluate(pred)
        channels.append(scores.reset_index().assign(seed=seed))
        tests.append(comparisons.assign(seed=seed))
        for split, part in scores.groupby(level="split"):
            diff = part.acc_pred_ml - part.acc_h_maj
            metrics = part.filter(regex="^(acc_|f1_|auc_)").mean().to_dict()
            summary.append(dict(seed=seed, split=split, n_channels=len(part),
                                n_train=len(train), n_test=part.n_videos.sum(),
                                n_positive=part.n_positive.sum(), ties=diff.eq(0).sum(),
                                median_delta=diff.median(), sd_delta=diff.std(), **metrics))
    return {"channel_results": pd.concat(channels), "statistical_tests": pd.concat(tests),
            "summary": pd.DataFrame(summary)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=ROOT / "data/raw")
    parser.add_argument("--out", type=Path, default=ROOT / "results/mini-pilot")
    args = parser.parse_args()
    if args.out.exists():
        parser.error("Use --out with a new directory to preserve previous results")
    results = run(*split_data(read_sample(args.raw)))
    args.out.mkdir(parents=True, exist_ok=False)
    for name, frame in results.items():
        frame.to_csv(args.out / f"{name}.csv", index=False, lineterminator="\n")
    print(results["summary"].groupby("split").median().T)


if __name__ == "__main__":
    main()
