"""Synthetic planning scenarios only. Run from repo root with Python 3.11."""
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

SEED = 20261229
REPS = 10000


def simulate(n, sigma, shift=.05, step=.05):
    # Independent RNG streams per design. One alternative and one null.
    rng = np.random.default_rng([SEED, n, round(100*sigma), round(100*shift), round(100*step)])
    hits, zeros = 0, 0
    for _ in range(REPS // 250):
        x = rng.normal([shift, 0], sigma, (250, n, 2))
        d = np.round(np.clip(np.rint(x / step) * step, -1, 1), 12)
        if (np.count_nonzero(d, axis=1) <= 16).any():
            raise ValueError("Small sample needs exact signed ranks")
        p = wilcoxon(d, axis=1, method="approx", correction=False,
                     alternative="two-sided", zero_method="wilcox").pvalue
        # Two-test Holm: reject first hypothesis if first passes .025,
        # or the other passes .025 and first passes .05.
        hits += np.sum((p[:, 0] < .025) | ((p[:, 1] < .025) & (p[:, 0] < .05)))
        zeros += np.sum(d[:, :, 0] == 0)
    rate = hits / REPS
    return dict(n=n, sigma=sigma, shift=shift, step=step, zero_rate=zeros/(REPS*n),
                rejection=rate, mc_se=np.sqrt(rate*(1-rate)/REPS))


if __name__ == "__main__":
    rows = [simulate(n, sigma) for sigma in (.12, .15, .20) for n in (80, 120, 160, 200)]
    rows.extend([simulate(200, .20, shift=0), simulate(200, .20, step=.10),
                 simulate(200, .25), simulate(200, .20, shift=.025)])
    print(pd.DataFrame(rows).to_csv(index=False, lineterminator="\n", float_format="%.5f"), end="")
