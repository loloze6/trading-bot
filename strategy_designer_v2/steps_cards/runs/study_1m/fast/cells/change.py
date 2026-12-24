"""What changed in 2026 for the largest expected moves? Written before its figures (2026-12-24). Observation, 2018-09 to 2026-08-31.   VENV_PYTHON -W ignore cells/change.py -> tables/change.json
ASKED BECAUSE: in 2026 the falls no longer come back (-234 bps, 3 falls), the bot's hourly trades in the largest fifth lose (-21 +/- 33; 2025 -32 +/- 46), the state after a fall gives -25 +/- 60. The first question is whether
anything changed at all: 8 months are short.
Coins: the 25 most traded at the time, dead ones in. LARGE = a coin-hour whose expected next 4 hours are in the largest fifth of the year before.
1 DOES THE FORECAST STILL SEE THEM? by year: share of coin-hours in it; of the really largest fifth of 4-hour moves of the year, how many it holds (chance = that share); the move that comes there and elsewhere.
2 WHAT KIND OF LARGE? by year, in LARGE: average |4 h move|; how alike the coins move (average link of the coins' hourly moves with the market's); share of LARGE hours that follow a 24-hour fall; how many separate stretches of the market
  (hours with 1 coin in 3 or more in it, 48 hours apart) and how long.
3 WHAT FOLLOWS, the market's own move: link between its last L hours and its next L (1, 4, 24) in LARGE stretches and outside, by year, error by blocks of 3 days: minus = it comes back, plus = it goes on.
4 IS 2026 OUT OF THE ORDINARY? For the state after a fall (market's next 24 hours, hours with 1 coin in 3 or more fallen in LARGE) and for the bot's hourly trades of the largest fifth: 2026's average beside every window of 8 months
  since 2018-09 (the bot: 2022): how many of 100 were as low or lower. Under 5 = something changed; else 8 months of bad luck do as well.
EXPECTED: the forecast holds; the coins more alike, moves smaller; 2026 is not out of the ordinary (10 to 30 windows of 100 as low).
Why this can't leak: a description of past days."""
import json, sys
import numpy as np, pandas as pd, shared as s
from shared import CACHE, T, FIRST, LAST, lm
C, V, M = s.prices(); F = C.ffill(limit=3); r = F.pct_change(fill_method=None).where(M.shift(1).eq(True)).clip(-.9, 3); m = r.mean(axis=1).fillna(0); P = pd.Series(np.exp(np.log1p(m).cumsum()), m.index); E = lm.expected({"close": C, "bar": "1h"}, 4).where(M); top = (lm.largest(E, .2).eq(True) & M)[FIRST:LAST]; mem = M[FIRST:LAST] & E[FIRST:LAST].notna(); mv = (F.shift(-4) / F - 1).abs()[FIRST:LAST].where(mem); past = (F / F.shift(24) - 1)[FIRST:LAST]; R = {}; ix = top.index; Y = range(2019, 2027); sh = top.sum(axis=1) / mem.sum(axis=1); on = sh >= 1 / 3
for y in Y:
    q = ix.year == y; t, a = top[q].to_numpy() & np.isfinite(mv[q].to_numpy()), mv[q].to_numpy(); ok = np.isfinite(a); big = ok & (a >= np.nanquantile(a, .8)); h = np.flatnonzero(on[q].to_numpy()); cut = np.flatnonzero(np.diff(h) > 48); ln = [len(w) for w in np.split(h, cut + 1)] if len(h) else []; rr = r[FIRST:LAST][q]; mm = m[FIRST:LAST][q]; o = on[q]
    R[y] = {"1 coin-hours in it, of 100": round(100 * t.sum() / ok.sum(), 1), "1 of the really largest fifth, held, of 100": round(100 * (t & big).sum() / big.sum(), 1), "1 next 4 h |move| %: in it, elsewhere": [round(100 * float(np.nanmean(a[t])), 2), round(100 * float(np.nanmean(a[ok & ~t])), 2)], "2 likeness of the coins: in stretches, outside": [round(float(rr[w].corrwith(mm[w]).where(rr[w].notna().sum() > 200).mean()), 2) if w.sum() > 200 else None for w in (o, ~o)], "2 after a 24-hour fall, of 100": round(100 * float((past[q].to_numpy() < 0)[t].mean())), "2 stretches, hours each on average": [len(ln), round(float(np.mean(ln)), 0) if ln else None]}
Z = np.log(P)
for L in (1, 4, 24):
    a, b = (Z - Z.shift(L))[FIRST:LAST], (Z.shift(-L) - Z)[FIRST:LAST]
    for n, w in (("in stretches", on), ("outside", ~on)):
        for y in Y:
            q = (ix.year == y) & w.to_numpy() & np.isfinite(a.to_numpy()) & np.isfinite(b.to_numpy()); x, u = a[q], b[q]
            if q.sum() < 200: continue
            x, u = (x - x.mean()) / x.std(), (u - u.mean()) / u.std(); c = float((x * u).mean()); g = (x * u - c).groupby(x.index.floor("3D")).sum(); R[y][f"3 last {L} h and next {L} h, {n}: link, error"] = [round(c, 2), round(float((g ** 2).sum() ** .5 / len(x)), 2)]
f = (P.shift(-24) / P - 1)[FIRST:LAST]; w = ((top & (past < 0)).sum(axis=1) / mem.sum(axis=1) >= 1 / 3) & f.notna(); st = np.flatnonzero(w.to_numpy()); fst = [i for j, i in enumerate(st) if j == 0 or i - st[j - 1] > 48]; ev = f.iloc[fst]
import map as Mp; x = Mp.load(); b = x[(x.source == "bot 1h") & (x.SIZE == 4)]; bd = pd.DataFrame({"n": b.gain - b.cost - b.fund, "t": b.traded}).groupby(b.day).sum()
def windows(val, a):
    e = pd.Timestamp("2026-09-01"); now = val(pd.Timestamp("2026-01-01"), e); o = [val(t, t + pd.DateOffset(months=8)) for t in pd.date_range(a, "2025-12-31", freq="MS") if t + pd.DateOffset(months=8) <= pd.Timestamp("2026-01-01")]; o = np.array([v for v in o if np.isfinite(v)]); return {"2026, bps": round(1e4 * now), "windows of 8 months before": len(o), "middle": round(1e4 * float(np.median(o))), "as low or lower, of 100": round(100 * float((o <= now).mean()))}
mean = lambda q: float(q.mean()) if len(q) else np.nan
R["4 the market after a shared fall (1 in 3 or more), one vote a fall"] = {"falls": len(ev), "by year": {int(y): s.pair(v.to_numpy()) for y, v in ev.groupby(ev.index.year)}} | windows(lambda a, z: mean(ev[(ev.index >= a) & (ev.index < z)]), "2018-09-01")
R["4 the bot's hourly trades of the largest fifth, net a dollar"] = windows(lambda a, z: (lambda q: float(q.n.sum() / q.t.sum()) if len(q) > 10 else np.nan)(bd[(bd.index >= a) & (bd.index < z)]), "2022-01-01")
(T / "change.json").write_text(json.dumps(R, indent=1, default=str) + "\n"); K = list(R[2026]); print("years", list(Y)); [print(k, [R[y].get(k) for y in Y]) for k in K]; [print(k, v) for k, v in R.items() if isinstance(k, str)]
