"""Dig 13: Binance's moves on the 36 whole days, and the ones drawn to be looked at on Kraken.   VENV_PYTHON follow/moves.py -> follow/moves.json (drawn), follow/counts.json (all, by day)
Written before any price of Kraken is put beside them. Binance's trades alone.
CHANGED before any Kraken price was seen (2026-12-24, 21:05 Paris): the first count, on the last trade, gave CRV 700 moves of 20 bps in 1 second a day: its price step on Binance is that large, and trades jump between the two sides. PRICE is now the middle seen through the trades (data.middle): half way between the last buyer's and the last seller's price.
A MOVE of X bps in w seconds, ended at t: the first trade that puts the price X bps or more from the price in force at t - w. X = 5, 10, 20, 50; w = 1, 5, 30, 60. Moves of the same minute count once: after one of a cell (X, w), none of that cell for 60 s.
COUNTS: each cell, each coin, moves a day, calm and agitated: the second factor.
DRAWN, to fetch Kraken's book around them: by coin, year and X, moves of X in any w (the first w to reach it, the shortest if several, 60 s apart), up to 24: half in agitated days, half in calm ones where they exist; seed 13. Their cell w is kept; what is measured is by X, and by w beside.
A day's part: moves of the first 2 and last 7 minutes of a day are not drawn (the window would leave the day's file).
Why this can't leak: a move is dated by the trade that completes it, nothing later is used."""
import json
import numpy as np
from numba import njit
from multiprocessing import Pool
import data as D
XS, WS = (5, 10, 20, 50), (1, 5, 30, 60)
@njit(cache=True)
def find(t, p, X, w):
    """times and ways of the moves of one cell"""
    o, s, j, last = [0.], [0.], 0, -1e18
    for i in range(len(t)):
        while j + 1 < i and t[j + 1] <= t[i] - w: j += 1
        if t[j] > t[i] - w or t[i] - last < 60000: continue
        r = 1e4 * (p[i] / p[j] - 1)
        if abs(r) >= X: o.append(t[i]); s.append(1. if r > 0 else -1.); last = t[i]
    return np.array(o)[1:], np.array(s)[1:]
def day(a):
    c, q = a; b = D.trades(c, q["day"]); t, p = D.middle(b); N, M = {}, []
    for X in XS:
        allm = []
        for w in WS: o, s = find(t, p, X, w * 1000.); N[f"{X}|{w}"] = len(o); allm += [(x, w, int(z)) for x, z in zip(o, s)]
        allm.sort(); last = -1e18; d0 = D.ms(q["day"])
        for x, w, z in allm:
            if x - last >= 60000:
                last = x
                if d0 + 120000 <= x <= d0 + 86400000 - 420000: M.append({"coin": c, "day": q["day"], "kind": q["kind"], "X": X, "w": w, "t": int(x), "way": z})
    return c, q, N, M, float((b[:, 1] * b[:, 2]).sum())
if __name__ == "__main__":
    with Pool(4) as p: R = p.map(day, [(c, q) for c in D.COINS for q in D.PLAN], chunksize=6)
    g = np.random.default_rng(13); J = []
    for c in D.COINS:
        for y in ("2024", "2025", "2026"):
            for X in XS:
                L = {k: [m for r in R if r[0] == c for m in r[3] if m["X"] == X and m["day"][:4] == y and m["kind"] == k] for k in ("agitated", "calm")}; n = {k: min(12, len(v)) for k, v in L.items()}
                for k, o in (("agitated", "calm"), ("calm", "agitated")): n[k] = min(len(L[k]), 24 - n[o])
                for k, v in L.items(): J += [v[i] for i in sorted(g.choice(len(v), n[k], replace=False))] if v else []
    (D.HERE / "moves.json").write_text("[\n" + ",\n".join(json.dumps(j) for j in J) + "\n]\n"); W = {"agitated": .2, "calm": .8}; T = {c: {f"{X}|{w}": {k: round(float(np.mean([r[2][f"{X}|{w}"] for r in R if r[0] == c and r[1]["kind"] == k])), 1) for k in W} for X in XS for w in WS} for c in D.COINS}; [T[c].update({f"{X}|any": {k: round(float(np.mean([sum(m["X"] == X for m in r[3]) for r in R if r[0] == c and r[1]["kind"] == k])), 1) for k in W} for X in XS}) for c in D.COINS]; (D.HERE / "counts.json").write_text(json.dumps(T, indent=0) + "\n")
    print(len(J), "moves drawn"); [print(c, {k: list(v.values()) for k, v in T[c].items()}) for c in D.COINS]; print({c: [sum(j["coin"] == c and j["X"] == X for j in J) for X in XS] for c in D.COINS})
