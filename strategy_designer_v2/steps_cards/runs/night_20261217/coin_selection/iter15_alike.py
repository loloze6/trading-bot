"""Iteration 15: how much of the coins' differences in what v8 earns is real, and how much is luck?

Split-half reliability on the same span: each coin's Sharpe after costs on the odd calendar months against the even
months (interleaved, so both halves see the same markets). The rank and linear correlation across the coins is the
halves' reliability r; for the whole span, Spearman-Brown 2r / (1 + r); the real spread across coins = the observed
spread x sqrt(that reliability). Groups: the tested coins, the pool of 28; spans from 2022, and all days.
Stability: the median r over 300 random splits of the months into two halves (a better estimate than one split).
Luck figure: the share of 2,000 shuffles of the coins' labels in one half giving r at or above the observed.

Coins read: the pool (28). Years: 2016-2026-08 / 2022-2026-08.
Why this cannot leak: a description of finished records; chooses nothing.
"""
import json
import numpy as np
import pandas as pd
from scipy.stats import pearsonr
import cslib as lib

T = lib.load()
N = T["net"]
rng = np.random.default_rng(15)
sh = lambda s: float(s.mean() / s.std() * np.sqrt(365)) if len(s) > 60 and s.std() > 0 else np.nan
out = {}
for span, frm in (("from 2022", "2022-01-01"), ("all days", "2000-01-01")):
    X = N[N.index >= frm]
    odd = X.index.month % 2 == 1
    for gname, coins in (("tested", lib.POOL_TESTED), ("pool 28", lib.POOL)):
        a = pd.Series({c: sh(X[c][odd].dropna()) for c in coins})
        b = pd.Series({c: sh(X[c][~odd].dropna()) for c in coins})
        full = pd.Series({c: sh(X[c].dropna()) for c in coins})
        ok = a.notna() & b.notna()
        r = pearsonr(a[ok], b[ok])[0]
        rel = 2 * r / (1 + r) if r > 0 else 0.0
        null = []
        months = X.index.to_period("M")
        um = months.unique()
        for _ in range(300):
            flip = pd.Series(rng.random(len(um)) < 0.5, index=um)
            m = flip.reindex(months).to_numpy()
            aa = pd.Series({c: sh(X[c][m].dropna()) for c in coins})
            bb = pd.Series({c: sh(X[c][~m].dropna()) for c in coins})
            k = aa.notna() & bb.notna()
            null.append(pearsonr(aa[k], bb[k])[0])
        perm = [pearsonr(a[ok], rng.permutation(b[ok].values))[0] for _ in range(2000)]
        rmed = float(np.median(null))
        rel = 2 * rmed / (1 + rmed) if rmed > 0 else 0.0
        out[f"{gname}, {span}"] = {"coins": int(ok.sum()), "halves_r_odd_even": round(r, 3),
                                   "median_r_random_month_splits": round(rmed, 3),
                                   "luck_label_shuffle": round(float((np.array(perm) >= r).mean()), 4),
                                   "reliability_full_span": round(rel, 3), "observed_sd": round(float(full.std()), 3),
                                   "real_sd_estimate": round(float(full.std() * np.sqrt(rel)), 3),
                                   "mean": round(float(full.mean()), 3)}
        print(f"{gname}, {span}", out[f"{gname}, {span}"], flush=True)
(lib.HERE / "iter15_alike.json").write_text(json.dumps(out, indent=1))
