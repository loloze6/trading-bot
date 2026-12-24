"""Check on the judge of the lead (scales.py A), written before its figures: falls of J1 (coins 26 to 75) and of J3 (plainer falls of the 25) can be the SAME moments, counted twice when put together.   VENV_PYTHON -W ignore falls/scales/once.py
1 J1's falls within 72 hours of one of J3 are dropped; also J3 and J2 alone together. THE LEAD STANDS only if the gap is still 2 errors with each moment once.
2 A fraction can be large because the 24-hour fall is tiny: the same with falls of 3 % or more only.
3 LUCK: the labels fast / slow dealt again among the same falls (5,000): how often is the gap as large?
4 WHAT IT IS WORTH (one more look, said so): every plainer fall of the 25 coins from 2018, over 2 in 3, fast or slow; from 2022 on our 25 coins, bought an hour later, held 24 hours, own costs: times a year, net, by year, worst, % a day."""
import json
import numpy as np, pandas as pd, scales as z
from scales import s, T, world, share, events, costs, pair, se, CACHE, FAST
L0 = pd.DatetimeIndex(pd.read_csv(FAST / "cells/tables/shared.csv", parse_dates=["known at (UTC)"])["known at (UTC)"]); A = []; near = lambda t, X, h: len(X) > 0 and abs(X - t).min() <= pd.Timedelta(hours=h); keep = {}
for n, kind in (("J2", "kraken"), ("J3", "25"), ("J1", "next50")):
    F, M, P, need = world(kind); sh = share(F, M, 24, need); ix = sh.index; k = [i for i in events(sh, 2 / 3, 9, 48) if i + 25 < len(P) and (kind == "kraken" or ix[i] >= pd.Timestamp("2018-09-01"))]; keep[kind] = (k, P, ix)
    for i in k:
        t = ix[i] + pd.Timedelta("1h")
        if (n == "J3" and near(t, L0, 72)) or (n == "J1" and near(t, L0, 24)): continue
        d = P[i] / P[i - 24] - 1; A.append({"judge": n, "t": t, "d": d, "part": (P[i] / P[i - 4] - 1) / d, "next": P[i + 24] / P[i] - 1})
A = pd.DataFrame(A); J3 = pd.DatetimeIndex(A.t[A.judge == "J3"]); A["twice"] = [q.judge == "J1" and near(q.t, J3, 72) for q in A.itertuples()]; R = {"J1 falls that J3 already holds": f"{int(A.twice.sum())} of {int((A.judge == 'J1').sum())}"}; g = np.random.default_rng(0)
def gap(q):
    f = (q.part >= .5).to_numpy(); v = q.next.to_numpy(); a, b = v[f], v[~f]; d = a.mean() - b.mean(); e = (se(a) ** 2 + se(b) ** 2) ** .5; null = np.array([(lambda p: p[f].mean() - p[~f].mean())(g.permutation(v)) for _ in range(5000)]); return {"fast": pair(a), "slow": pair(b), "gap, error": [round(1e4 * float(d)), round(1e4 * float(e))], "labels dealt again: as large, of 100": round(100 * float((null >= d).mean()), 1)}
once = A[~A.twice]; R["each moment once"] = gap(once); R["J2 and J3 only"] = gap(A[A.judge != "J1"]); R["each moment once, falls of 3 % or more"] = gap(once[once.d <= -.03]); R["J1 alone, moments J3 and the list do not hold"] = gap(once[once.judge == "J1"])
k, P, ix = keep["25"]; C = pd.read_pickle(CACHE / "spot.pkl")["close"]; F = C.ffill(limit=6).reindex(ix); old = C.notna().cumsum().reindex(ix) > 2160; K, _ = costs(); W = []
for i in k:
    if ix[i].year < 2022: continue
    c = [x for x in F if old[x].iloc[i] and np.isfinite(F[x].iloc[i]) and np.isfinite(F[x].iloc[i + 25])]; q = F[c].iloc[i + 1:i + 26]; q = (q / q.iloc[0]).ffill().mean(axis=1) - 1; W.append({"y": ix[i].year, "fast": (P[i] / P[i - 4] - 1) / (P[i] / P[i - 24] - 1) >= .5, "net": q.iloc[-1] - 2 * K.loc[c, ix[i].year].mean(), "low": q.min()})
W = pd.DataFrame(W)
for n, q in (("fast", W[W.fast]), ("slow", W[~W.fast]), ("all", W)): R[f"4 our 25 coins from 2022, {n} falls: an hour later, 24 h, net"] = {"falls": len(q), "times a year": round(len(q) / 4.667, 1), "net bps, error": pair(q.net.to_numpy())[:2], "up, of 100": round(100 * float((q.net > 0).mean())), "worst event, lowest inside %": [round(100 * float(q.net.min()), 1), round(100 * float(q.low.min()), 1)], "% of the account a day": round(100 * float(q.net.sum()) / (4.667 * 365), 3), "by year": {int(y): [round(1e4 * float(v.net.mean())), len(v)] for y, v in q.groupby("y")}}
(T / "once.json").write_text(json.dumps(R, indent=1) + "\n"); [print(a, json.dumps(b)) for a, b in R.items()]
