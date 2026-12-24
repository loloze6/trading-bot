"""Dig 3, step 3: why do purchases earn when a large move is expected? Written after the map (map.py), before any figure here (2026-12-24). Observation, 2022-01 to 2026-08; these years prove nothing alone.
  VENV_PYTHON -W ignore cells/why.py    -> tables/why.json
FROM THE MAP: 6 cells of 289 net above 0 in each of the 5 years (0.5 on dealt days); 5 are BUY, SIZE 4 (the largest fifth of expected moves), MOVE 2 to 4 (usual daily move at least 13 times the cost in and out), by four
sources: learning, scales, shapes, size. SEEN FIRST, NAMED AFTER: whatever comes below describes, it does not prove. THE STATE, from here on: MOVE 2 or more and SIZE 4.
1 THE STATE, ALL SOURCES: purchases and sales, net a dollar by year and by source, error by days; the same on the 40 deals (how often are the 5 years above 0?).
2 IS IT THE STATE OR THE SIGNAL? Every coin-hour in the state is bought, and held 1, 4, 8, 24, 72 hours, with no signal at all; by year; beside every other coin-hour. And in two halves: the coin's last 24 hours were a fall, or
  a rise. Before cost; the cost in and out is given. Error: days.
3 WHAT THE SIGNAL ADDS: each purchase in the state, less what the state gives on average that year for the same number of hours held, by source.
4 WHO CARRIES IT: share of the gain made by the 10 best days of entry; coins above 0; hours; the state itself by coin.
5 OTHER COINS, never used here: the coins ranked 26 to 75 by dollars traded at the time on Binance (recent_cache/all.pkl, 2022 to 2024 only, dead ones in): the same state (SIZE 4 by the same forecast; MOVE cannot be had, their
  cost is not known), the same two halves.
6 THE TWO FACTORS: distinct openings a day, hours held, days with any, dollars that could go through: 1 % of what Kraken Futures trades of the coin in an average hour of the year.
EXPECTED: most of it is the state after a FALL (direction 8: falls in agitation come back), not the signals; a rise gives nothing; carried by a few days; weaker in 2025 and 2026 as in the register.
Why this can't leak: the state uses hours closed; gains start at the next hour."""
import json, sys
import numpy as np, pandas as pd, map as M
from map import CACHE, T, YEARS, N
sys.path.insert(0, str(M.HERE)); import build as b; from build import r, fast
x = M.load(); R = {}; inn = (x.MOVE >= 2) & (x.SIZE == 4); show = lambda g: [round(float(v), 1) for v in g]
def err(net, w, day): s = pd.DataFrame({"n": net, "w": w, "d": day}).groupby("d").sum(); q = s.n.sum() / s.w.sum(); return 1e4 * q, 1e4 * float(((s.n - q * s.w) ** 2).sum() ** .5 / s.w.sum()), len(s)
fam = ["learning", "scales", "shapes", "size", "belief", "premium", "hours", "events", "bot 1h"]
for side in ("buy", "sell"):
    for s in ["every source, equal dollars", *fam]:
        q = x[inn & (x.SIDE == side) & (True if s[0:5] == "every" else x.source == s)].copy(); k = 1 / q.groupby("source").traded.transform("sum"); o = {}
        q[["gain", "cost", "fund", "traded", *range(N)]] = q[["gain", "cost", "fund", "traded", *range(N)]].mul(k, axis=0)
        for y, g in q.groupby("year"): v, e, d = err(g.gain - g.cost - g.fund, g.traded, g.day); o[int(y)] = {"net": round(v, 1), "error": round(e, 1), "before cost": round(1e4 * g.gain.sum() / g.traded.sum(), 1), "days": d}
        Z = pd.DataFrame({y: 1e4 * (g[list(range(N))].sum() - (g.cost + g.fund).sum()) / g.traded.sum() for y, g in q.groupby("year")}); o["deals with the 5 years above 0, of 40"] = int((Z > 0).all(axis=1).sum()); o["all years: net, error"] = show(err(q.gain - q.cost - q.fund, q.traded, q.day)[:2]); R[f"1 {side}, {s}"] = o
m, z, _ = pd.read_pickle(CACHE / "classes.pkl"); C = r.binance("1h")["close"]; F = C.ffill(limit=3); K = b.costs(); S = (m >= 2) & (z == 4); known = m.notna() & z.notna(); past = (F / F.shift(24) - 1).reindex(m.index); cst = pd.DataFrame({c: 2 * K.loc[c].reindex(m.index.year).to_numpy() for c in m}, m.index)
def state(S, F, idx, cost=None, years=YEARS):
    o = {}
    for H in (1, 4, 8, 24, 72):
        f = (F.shift(-H) / F - 1).reindex(idx)
        for y in years:
            g = f[idx.year == y].where(S[idx.year == y]).stack(); v, e, d = err(g.to_numpy(), np.ones(len(g)), g.index.get_level_values(0).normalize() if H <= 24 else g.index.get_level_values(0).to_period("W")); o.setdefault(H, {})[int(y)] = [round(v, 1), round(e, 1)]
    if cost is not None: o["cost in and out, by year"] = [round(1e4 * float(cost[idx.year == y].where(S[idx.year == y]).stack().mean()), 1) for y in years]
    o["coin-hours, of 100"] = [round(100 * float(S[idx.year == y].sum().sum() / max(F.reindex(idx)[idx.year == y].notna().sum().sum(), 1)), 1) for y in years]; return o
for n, w in (("the state", S), ("the state, after a 24-hour FALL", S & (past < 0)), ("the state, after a 24-hour RISE", S & (past > 0)), ("every other coin-hour", known & ~S), ("every other, after a fall", known & ~S & (past < 0))): R[f"2 {n}: bought and held 1, 4, 8, 24, 72 hours, bps before cost and error"] = state(w, F, m.index, cst)
lnF = {}; q = x[inn & (x.SIDE == "buy") & (x.hours <= 72)].copy(); q["H"] = np.select([q.hours <= 1, q.hours <= 4, q.hours <= 8, q.hours <= 24], [1, 4, 8, 24], 72); base = R["2 the state: bought and held 1, 4, 8, 24, 72 hours, bps before cost and error"]; q["alike"] = [base[h][y][0] * 1e-4 * hr / h for h, y, hr in zip(q.H, q.year, q.hours)]
q["size1"] = q.traded / 2; q["add"] = q.gain - q.alike * q.size1
for s in fam: g = q[q.source == s]; R[f"3 {s}: purchases in the state held 72 hours or less: gain before cost a dollar in, and what the signal adds, by year"] = {int(y): [round(1e4 * h.gain.sum() / h.size1.sum(), 1), *show(err(h["add"], h.size1, h.day)[:2])] for y, h in g.groupby("year")} if len(g) > 200 else "too few"
for s in ("learning", "scales", "shapes", "size"): g = x[inn & (x.SIDE == "buy") & (x.source == s)]; net = g.gain - g.cost - g.fund; d = net.groupby(g.day).sum(); c = net.groupby(g.coin).sum(); R[f"4 {s}"] = {"gain of its 10 best days over the whole": round(float(d.nlargest(10).sum() / d.sum()), 2), "days": len(d), "days above 0, of 100": round(100 * float((d > 0).mean())), "coins above 0": f"{int((c > 0).sum())} of {len(c)}", "by coin, net bps": (1e4 * c / g.groupby("coin").traded.sum()).round(0).sort_values().to_dict()}
g = x[inn & (x.SIDE == "buy") & x.source.isin(["learning", "scales", "shapes", "size"])]; u = g.drop_duplicates(["entry", "coin"]); px = fast.panel("1h", observe=True) if False else None
R["6 factors, by source"] = {s: {"openings a day (each coin-hour once)": round(len(h.drop_duplicates(["entry", "coin"])) / 1704, 2), "hours held": round(float((h.hours * h.traded).sum() / h.traded.sum()), 1), "days with one, of 100": round(100 * h.day.nunique() / 1704)} for s, h in g.groupby("source")}
a = pd.read_pickle(b.Path.home() / "recent_cache/all.pkl"); A, V = a["close"].astype(float), a["value"].astype(float); ours = set(C) | {"ICP", "CVX", "QNT", "MANA"}; keep = [c for c in A if c not in ours]; day = V.resample("D").sum(min_count=1).rolling(30, min_periods=20).mean().shift(1); old = A.notna().cumsum() > 2160; rk = day.reindex(A.index.normalize()).set_axis(A.index).where(old & A.notna()).rank(axis=1, ascending=False)
mem = ((rk > 25) & (rk <= 75))[keep]; A = A[keep].loc[:, mem.any()]; mem = mem[A.columns]; import large_moves as lm; E = lm.expected({"close": A, "bar": "1h"}, 4).where(mem); top = lm.largest(E, .2).eq(True) & mem; G = A.ffill(limit=3); idx = A["2022":"2024-12-27"].index; top, p2 = top.reindex(idx), (G / G.shift(24) - 1).reindex(idx); print("other coins", A.shape[1])
for n, w in (("large move expected", top), ("the same, after a 24-hour FALL", top & (p2 < 0)), ("the same, after a 24-hour RISE", top & (p2 > 0)), ("every other coin-hour", mem.reindex(idx) & ~top)): R[f"5 coins ranked 26 to 75, never used: {n}"] = state(w, G, idx, None, (2022, 2023, 2024))
(T / "why.json").write_text(json.dumps(R, indent=1, default=str) + "\n")
for k, v in R.items(): print(k, "|", json.dumps(v, default=str)[:900])
