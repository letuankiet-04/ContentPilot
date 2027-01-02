"""Preflight counts only. No fitting, seed tuning, scoring or final ID selection."""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import nct, t

ROOT = Path(__file__).resolve().parents[1]
DATES = {"calendar": ("2018-10-01", "2019-01-01"),
         "earlier": ("2018-07-01", "2018-10-01")}


def phases(data, design):
    if design == "within":
        g = data.groupby("channel", sort=False)
        n = g.y.transform("size")
        i = g.cumcount()
        return np.select([i < (7*n)//10, i < (8*n)//10], [0, 1], default=2)
    val, test = DATES[design]
    return np.select([data.day_id < val, data.day_id < test], [0, 1], default=2)


def counts(data, design, coverage):
    data = data.sort_values(["channel", "day_id"]).copy()
    data["phase"] = phases(data, design)
    by = data.groupby(["channel", "phase"], sort=False).y
    n = by.size().unstack(fill_value=0).reindex(columns=range(3), fill_value=0)
    pos = by.sum().unstack(fill_value=0).reindex(columns=range(3), fill_value=0)
    mixed = (pos > 0) & (pos < n)
    rows = []
    for train, val, test in [(1, 1, 2), (20, 5, 10), (20, 5, 20)]:
        ok = (n[0] >= train) & (n[1] >= val) & (n[2] >= test)
        valid = ok & mixed[2]
        rows.append(dict(coverage=coverage, design=design, train_min=train, val_min=val,
                         test_min=test, channels=len(n), enough=int(ok.sum()),
                         test_zero=int((ok & pos[2].eq(0)).sum()),
                         test_one=int((ok & pos[2].eq(n[2])).sum()),
                         auc_valid=int(valid.sum()), test_videos=int(n.loc[valid, 2].sum()),
                         val_and_test_mixed=int((valid & mixed[1]).sum())))
    return rows


def power(n, folds, sd, icc, effect=.03):
    """P(lower bound > 0) for a two-sided 95% fold t interval."""
    if folds < 2 or n < folds or n % folds or sd <= 0 or not 0 <= icc < 1:
        raise ValueError("Invalid balanced cluster design")
    se = sd * np.sqrt((icc + (1-icc)/(n//folds))/folds)
    return nct.sf(t.ppf(.975, folds-1), folds-1, effect/se)


def plan(available, folds, sd, icc):
    # Each regime >= 90% implies joint success >= 80% by the union bound.
    max_size = available // folds
    if not max_size:
        raise ValueError("Too few channels")
    lo, hi = 1, max_size + 1
    while lo < hi:
        mid = (lo+hi)//2
        if power(mid*folds, folds, sd, icc) >= .90:
            hi = mid
        else:
            lo = mid+1
    feasible = lo <= max_size
    n = min(lo, max_size)*folds
    prob = power(n, folds, sd, icc)
    planned = power(1200, folds, sd, icc) if available >= 1200 and 1200 % folds == 0 else np.nan
    return dict(at_1200_one=planned, at_1200_joint_lower=np.maximum(0, 2*planned-1),
                available=available, assumed_clusters=folds, sd=sd, icc=icc,
                effect=.03, feasible=feasible, evaluated_n=n,
                required_n=n if feasible else None, positive_one=prob,
                joint_lower=max(0, 2*prob-1), null_one=power(n, folds, sd, icc, 0))


def main():
    data = pd.read_parquet(ROOT/".venv/v2_targets.parquet")
    data["day_id"] = pd.to_datetime(data.day_id)
    if data.duplicated(["channel", "day_id"]).any() or not data.y.isin([0, 1]).all():
        raise ValueError("Invalid target history")
    rows = []
    for dataset, name in [(data[data.tags_ok], "both"), (data, "title")]:
        for design in ("within", *DATES):
            rows.extend(counts(dataset, design, name))
    summary = pd.DataFrame(rows)
    if not (summary.test_zero + summary.test_one + summary.auc_valid).equals(summary.enough):
        raise ValueError("Invalid denominator")
    base = summary.query("coverage == 'both' and design == 'calendar' and test_min == 10")
    available = int(base.auc_valid.item())
    scenarios = pd.DataFrame([plan(available, k, sd, icc) for k in (20, 30, 40)
                              for sd, icc in ((.15, 0), (.15, .05), (.20, .10))])
    scenarios["required_n"] = scenarios.required_n.astype("Int64")
    summary.to_csv(ROOT/"results/auc_feasibility.csv", index=False, lineterminator="\n")
    scenarios.to_csv(ROOT/"results/auc_n_planning.csv", index=False,
                     float_format="%.6f", lineterminator="\n")
    print(summary.to_string(index=False))
    print(scenarios.to_string(index=False))


if __name__ == "__main__":
    main()
