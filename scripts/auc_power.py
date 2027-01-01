"""Synthetic paired macro-AUC differences only. No model or research data."""
import numpy as np
import pandas as pd
from scipy.stats import t

SEED = 20261231
MARGIN = .03


def simulate(n, sd=.15, icc=.05, shift=.03, folds=10, reps=2000, draws=499):
    """Balanced folds, paired regimes, independent folds, cross-regime rho=.5."""
    if reps < 1 or draws < 1 or folds < 2 or n < folds or n % folds or not 0 <= icc < 1:
        raise ValueError("Need equal fold sizes and valid ICC")
    rng = np.random.default_rng([SEED, n, folds, round(sd*1000), round(icc*1000)])
    totals = np.zeros(5)
    critical = t.ppf(.975, folds - 1)
    for start in range(0, reps, 100):
        size = min(100, reps-start)

        def correlated(count):
            x = rng.normal(size=(size, 2, count))
            x[:, 1] = .5*x[:, 0] + np.sqrt(.75)*x[:, 1]
            return x

        shared = np.repeat(correlated(folds), n//folds, axis=2)
        d = shift + sd*(np.sqrt(icc)*shared + np.sqrt(1-icc)*correlated(n))
        d = np.clip(d, -1, 1)
        estimate = d.mean(axis=2)
        # Common resampling weights preserve regime pairing. Independent banks per batch.
        weights = rng.multinomial(n, np.full(n, 1/n), size=draws) / n
        boot = (d.reshape(-1, n) @ weights.T).reshape(size, 2, draws)
        lower = np.quantile(boot, .025, axis=2)
        means = d.reshape(size, 2, folds, -1).mean(axis=3)
        robust = estimate - critical*means.std(axis=2, ddof=1)/np.sqrt(folds)
        positive = lower > 0
        passes = positive & (estimate >= MARGIN)
        totals += [positive[:, 0].sum(), positive.all(axis=1).sum(),
                   passes.all(axis=1).sum(), (robust > 0).all(axis=1).sum(),
                   (passes & (robust > 0)).all(axis=1).sum()]
    keys = ["positive_one", "positive_both", "margin_both", "fold_positive_both",
            "margin_and_fold_both"]
    return dict(n=n, sd=sd, icc=icc, shift=shift, folds=folds, reps=reps, draws=draws,
                **dict(zip(keys, totals/reps)))


if __name__ == "__main__":
    rows = [simulate(n, sd, icc, shift) for n in (100, 200, 400, 800)
            for sd, icc in ((.15, 0), (.15, .05), (.20, .10))
            for shift in (0, .03, .05)]
    rows.extend(simulate(n, folds=k, shift=shift)
                for k in (5, 20, 40) for n in (400, 800) for shift in (0, .03, .05))
    print(pd.DataFrame(rows).to_csv(index=False, lineterminator="\n", float_format="%.4f"), end="")
