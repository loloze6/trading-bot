"""Iteration 12: "moving on its own": a coin's character (coin choice) or a coin's moment (sizing)?

The reasoning layer read the correlation with the market over 60 days, day by day (coin_traits.py). Split it in two,
both known at the previous close:
  slow = the correlation over the 365 days before (the coin's character; what a coin list can use)
  fast = the 60-day correlation less the slow one (the coin's moment; what only a day-by-day scale can use)
At every month start from 2018-01, for every pool coin with 365 days of record before it: the rank correlation (IC) of
slow, of the 60-day value, and of fast with what v8 earns on the coin in the following month (its net return at its
coin factor, measured before the date). Mean over the months and t, before 2022 and from 2022. And the time view: per
coin, its months ranked by fast against its own months' earnings (within coin, so the coin's character drops out).

Coins read: the pool (28); the market from the 30 readable coins. Years: 2017-2026-08.
Why this cannot leak: correlations from daily closes before each month start; coin factors before it; outcome after.
"""
import json
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
import cslib as lib
import iter2_traits as it

T = it.T
N, G, A = T["net"], T["gross"], T["active"]
R, M = it.R, it.M
months = pd.date_range("2018-01-01", "2026-08-01", freq="MS")
rows = []
for d0, d1 in zip(months[:-1], months[1:]):
    cf = lib.coin_factors(G, A, d0)
    for c in lib.POOL:
        past = N[c][N.index < d0].dropna()
        x = R[c][(R.index < d0)].dropna()
        if len(past) < 365 or len(x) < 365:
            continue
        x365 = x[x.index >= d0 - pd.Timedelta(days=365)]
        x60 = x[x.index >= d0 - pd.Timedelta(days=60)]
        if len(x60) < 40:
            continue
        s = x365.corr(M.reindex(x365.index))
        f60 = x60.corr(M.reindex(x60.index))
        y = N[c][(N.index >= d0) & (N.index < d1)].dropna()
        if len(y) < 15:
            continue
        rows.append({"d0": d0, "coin": c, "slow": s, "f60": f60, "fast": f60 - s, "out": y.mean() * cf[c] * 365 * 100})
P = pd.DataFrame(rows)
P.to_csv(lib.HERE / "iter12_panel.csv", index=False, float_format="%.4g")
out = {}
for part, q in (("before 2022", P.d0 < "2022-01-01"), ("from 2022", P.d0 >= "2022-01-01"), ("all", P.d0.notna())):
    p = P[q]
    res = {}
    for k in ("slow", "f60", "fast"):
        ics = [spearmanr(g[k], g.out)[0] for _, g in p.groupby("d0") if len(g) >= 6]
        ics = np.array(ics)
        res[k] = {"mean_ic": round(float(ics.mean()), 3), "t": round(float(ics.mean() / ics.std(ddof=1) * np.sqrt(len(ics))), 2), "months": len(ics)}
    # within coin: each coin's months, fast against earnings (rank correlation per coin), averaged over coins
    w = [spearmanr(g.fast, g.out)[0] for _, g in p.groupby("coin") if len(g) >= 12]
    w = np.array(w)
    res["within_coin_fast"] = {"mean": round(float(w.mean()), 3), "t": round(float(w.mean() / w.std(ddof=1) * np.sqrt(len(w))), 2), "coins": len(w)}
    w = [spearmanr(g.f60, g.out)[0] for _, g in p.groupby("coin") if len(g) >= 12]
    w = np.array(w)
    res["within_coin_f60"] = {"mean": round(float(w.mean()), 3), "t": round(float(w.mean() / w.std(ddof=1) * np.sqrt(len(w))), 2), "coins": len(w)}
    out[part] = res
    print(part, json.dumps(res))
(lib.HERE / "iter12_slow_fast.json").write_text(json.dumps(out, indent=1))
