"""Dig 3, step 5: does a fall come back when the coin falls ALONE, or when many fall TOGETHER? Written after factors.py, before any figure here (2026-12-24). Observation 2022-01 to 2026-08.
  VENV_PYTHON -W ignore cells/together.py   -> tables/together.json
WHY ASKED: counted by coin-hour, `the state, after a fall` gives +90, +94, +110, +65, -25 bps in the next 24 hours (2022 to 2026); an account that shares its money makes -7, +68, +33, -13, +5 a dollar before cost. A coin-hour count
gives an hour with 20 coins 20 votes; an account gives it one.
MEASURE: at each hour, how many of the coins listed are in the state after a fall: under 1 in 10, 1 in 10 to 1 in 3, 1 in 3 to 2 in 3, more. The average of the next 24 hours of those coins, EACH HOUR ONE VOTE; and what is the
market's (all coins listed, the same hours) and the coin's own (the difference). Error: an hour's 24-hour gains overlap, so by blocks of 3 days. By year. The same on the coins ranked 26 to 75 (never used), 2022 to 2024.
And learning's purchases opened in the state, by the same share, net a dollar.
EXPECTED: alone, nothing or worse (news of the coin's own); together, it comes back, and it is the market that does, not the coin's own part (direction 8: "the coin's own part does not come back").
Why this can't leak: shares and state use closed hours; gains start at the next hour."""
import json, sys
import numpy as np, pandas as pd, map as M
from map import CACHE, T, YEARS
sys.path.insert(0, str(M.HERE)); import build as b; from build import r, fast
B = [0, .1, 1 / 3, 2 / 3, 1.01]; LAB = ["under 1 in 10", "1 in 10 to 1 in 3", "1 in 3 to 2 in 3", "more"]; R = {}
def look(S, F, live, years):
    f = F.shift(-24) / F - 1; own = f.where(S).mean(axis=1); al = f.where(live).mean(axis=1); sh = S.sum(axis=1) / live.sum(axis=1).replace(0, np.nan); k = pd.cut(sh.where(S.any(axis=1)), B, labels=LAB, right=False); o = {}
    def line(v): v = v.dropna(); g = v.groupby(v.index.floor("3D")); e = float(((g.sum() - v.mean() * g.size()) ** 2).sum() ** .5 / len(v)) if len(v) else np.nan; return [round(1e4 * float(v.mean()), 0), round(1e4 * e, 0)] if len(v) > 24 else None
    for l in LAB:
        for y in [*years, "all"]: q = (k == l) & ((k.index.year == y) if y != "all" else True); o.setdefault(l, {})[str(y)] = {"next 24 h": line(own[q]), "of it the market's": line(al[q]), "the coins' own": line((own - al)[q]), "hours": int(q.sum()), "blocks of 3 days": int(own[q].dropna().index.floor("3D").nunique())}
    return o, sh
C = r.binance("1h")["close"]; F = C.ffill(limit=3); m, z, _ = pd.read_pickle(CACHE / "classes.pkl"); live = m.notna() & z.notna(); past = (F / F.shift(24) - 1).reindex(m.index); S = (m >= 2) & (z == 4) & (past < 0); R["our 25"], sh = look(S, F.reindex(m.index), live, YEARS)
x = M.load(); g = x[(x.source == "learning") & (x.SIDE == "buy") & (x.MOVE >= 2) & (x.SIZE == 4)].copy(); st = ((m >= 2) & (z == 4)).sum(axis=1) / live.sum(axis=1); g["k"] = pd.cut(st.reindex(g.entry - pd.Timedelta("1h")).to_numpy(), B, labels=LAB, right=False); g["net"] = g.gain - g.cost - g.fund
R["learning's purchases in the state, by the share of coins in the state (fall or rise): net bps, error, trades"] = {l: {str(y): (lambda q: [round(1e4 * float(q.net.sum() / q.traded.sum()), 1), round(1e4 * float(((q.net - q.net.sum() / q.traded.sum() * q.traded).groupby(q.day).sum() ** 2).sum() ** .5 / q.traded.sum()), 1), len(q)] if len(q) > 20 else None)(g[(g.k == l) & ((g.year == y) if y != "all" else True)]) for y in [*YEARS, "all"]} for l in LAB}
a = pd.read_pickle(b.Path.home() / "recent_cache/all.pkl"); A, V = a["close"].astype(float), a["value"].astype(float); keep = [c for c in A if c not in set(C) | {"ICP", "CVX", "QNT", "MANA"}]; day = V.resample("D").sum(min_count=1).rolling(30, min_periods=20).mean().shift(1); rk = day.reindex(A.index.normalize()).set_axis(A.index).where((A.notna().cumsum() > 2160) & A.notna()).rank(axis=1, ascending=False); mem = ((rk > 25) & (rk <= 75))[keep]; A = A[keep].loc[:, mem.any()]; mem = mem[A.columns]
import large_moves as lm; E = lm.expected({"close": A, "bar": "1h"}, 4).where(mem); top = lm.largest(E, .2).eq(True) & mem; G = A.ffill(limit=3); idx = A["2022":"2024-12-27"].index; R["coins ranked 26 to 75, never used"] = look((top & (G / G.shift(24) - 1 < 0)).reindex(idx), G.reindex(A.index).loc[idx[0]:"2024-12-31"].reindex(idx), mem.reindex(idx), (2022, 2023, 2024))[0]
(T / "together.json").write_text(json.dumps(R, indent=1) + "\n")
for n, o in R.items():
    print(n)
    for l, v in o.items(): print("  ", l, json.dumps(v))
