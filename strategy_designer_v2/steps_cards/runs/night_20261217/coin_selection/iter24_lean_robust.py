"""Iteration 24: is the lean toward the most traded coins only BTC and ETH? Year by year? A paired luck figure?

(A) The same leans (rank^1, ^2, ^3, top 5) on the tested coins without BTC and ETH (17 coins): a gradient of market
    size, or two coins?
(B) Per calendar year from 2022: Sharpe of rank^2 and of equal weights.
(C) Paired luck: the daily difference between the lean (each scaled to a 20 % fall on the judge part, as in iteration
    22) and equal weights, its mean; a block bootstrap of 30-day blocks (5,000) for the share of resamples where the
    mean difference is at or below 0.

Coins read: the tested coins (19). Years: 2022-01 to 2026-08 (reviews at every window start).
Why this cannot leak: as rules.py (weights and coin factors from the days before each review).
"""
import json
import numpy as np
import pandas as pd
import cslib as lib
import rules

N, G, A = rules.N, rules.G, rules.A
REV = [(d0, d1, rules.traits(d0), lib.coin_factors(G, A, d0)) for d0, d1 in rules.reviews()]


def series(pool, how):
    parts = []
    for d0, d1, tr, cf in REV:
        el = [c for c in pool if c in tr.index and not np.isnan(tr.loc[c, "volume"])]
        v = tr.loc[el, "volume"]
        if how.startswith("top "):
            el = list(v.sort_values(ascending=False).index[:int(how[4:])])
            w = pd.Series(1.0, index=el)
        elif how.startswith("rank^"):
            w = v.rank() ** float(how[5:])
        else:
            w = pd.Series(1.0, index=el)
        w = w / w.mean()
        x = N[(N.index >= d0) & (N.index < d1)][el] * pd.Series({c: cf[c] * w[c] for c in el})
        parts.append(x.mean(axis=1, skipna=True).dropna())
    return lib.chain(parts)


res = {}
rng = np.random.default_rng(24)
for pool_name, pool in (("tested 19", lib.POOL_TESTED), ("tested without BTC, ETH", [c for c in lib.POOL_TESTED if c not in ("BTC", "ETH")])):
    eq = series(pool, "equal")
    me = lib.measures(eq)
    res[f"equal, {pool_name}"] = me
    print(f"equal   {pool_name:26s} {me['sharpe']:.2f} / {me['at20']:.3f}")
    for how in ("rank^1", "rank^2", "rank^3", "top 5"):
        s = series(pool, how)
        m = lib.measures(s)
        # paired: each scaled to a 20 % fall, daily difference, block bootstrap
        a = s * (0.20 / m["worst_fall"])
        b = eq * (0.20 / me["worst_fall"])
        d = (a - b).dropna()
        blocks = [d.iloc[i:i + 30].to_numpy() for i in range(0, len(d), 30)]
        boots = np.array([np.concatenate([blocks[j] for j in rng.integers(0, len(blocks), len(blocks))]).mean() for _ in range(5000)])
        per_year = {int(y): [round(lib.measures(s[s.index.year == y])["sharpe"], 2), round(lib.measures(eq[eq.index.year == y])["sharpe"], 2)]
                    for y in sorted(set(s.index.year))}
        res[f"{how}, {pool_name}"] = {"m": m, "mean_daily_diff_pts_a_year": round(float(d.mean() * 365 * 100), 2),
                                      "paired_luck_block_bootstrap": round(float((boots <= 0).mean()), 4), "per_year_sharpe_lean_vs_equal": per_year}
        print(f"{how:7s} {pool_name:26s} {m['sharpe']:.2f} / {m['at20']:.3f}  diff {d.mean() * 36500:+.1f} pts/yr  paired luck {(boots <= 0).mean():.4f}  {per_year}", flush=True)
(lib.HERE / "iter24_lean_robust.json").write_text(json.dumps(res, indent=1, default=str))
