"""A38 of the facts register, rebuilt without reading failed_rise/: a coin that closes at a new 20-day high and does not lose it within 3 days: its own part over the next 5 days is -85, -67, -294 bps in 2022, 2025, 2026 and +233, +179, +179, +75, -24, +68 in 2018 to 2021, 2023, 2024.
  CACHE=DIR VENV_PYTHON fact_high.py   -> fact_high.json      (needs moving_lists.py, facts_fetch.py every, fetch_all_15m.py)
Coins: the 50 most traded pairs on Binance of each quarter (90 days before, listed 90 days, traded the day before, dead ones in; the 4 final coins never): spot to 2021, perpetuals from 2022. Daily closes (UTC).
NEW HIGH on day t: the close is above every close of the 20 days before, and no such high in the 20 days before t (its FIRST). HELD: none of the closes of t+1, t+2, t+3 is back at or under the level broken (the highest close of the 20 days before t).
THE 5 DAYS BEGIN AT THE CLOSE OF t+3, when "held" is known, and end at the close of t+8. OWN PART: the coin's move less the average of the 50 over the same days; a coin that stops counts at its last price. One vote a day t of signal. Errors from blocks of 14 days.
Asked before the result: by year; without the 10 best and 10 worst days; places 51 to 100; highs of 10 and 40 days; one more day late; from t itself (not known then: what the three days hide); first high after 5 days without one, and every high;
the same day's coins with the nearest gain (23 days to t+3) and no new 20-day high since t-20; luck: blocks of days dealt among the years 10,000 times: the gap hard less others (2022, 2025, 2026), and the best split of 3 years against 6 found afterwards.
HOLDS if the hard years are under 0 by 2 errors and the gap is as large by luck under 5 of 100 with the split found afterwards; MORE WEAKLY if the signs stay; BROKEN if they do not.
Why this can't leak: lists, highs and "held" are known at the close at which the 5 days begin; to 2026-08-31."""
import json, warnings; warnings.filterwarnings("ignore")
from itertools import combinations
from pathlib import Path
import numpy as np, pandas as pd
import fact_season as F
from fact_hot import C
HARD = (2022, 2025, 2026)
def spot():
    d, v = {}, {}
    for f in (C / "all15").glob("*USDT.pkl"):
        x = pd.read_pickle(f)
        if len(x) < 2000: continue
        s = x.close[(x.index.hour == 23) & (x.index.minute == 45)]; s.index = s.index.normalize(); d[f.stem] = s; v[f.stem] = x.dollars.resample("D").sum()
    return pd.DataFrame(d).asfreq("D").astype(float), pd.DataFrame(v).asfreq("D").fillna(0)
class Side:
    def __init__(s, P, V, a, z, lo=0, hi=50):
        first = P.apply(pd.Series.first_valid_index); s.P, s.a, s.z = P, pd.Timestamp(a), pd.Timestamp(z); s.m = pd.DataFrame(False, P.index, P.columns); one = pd.Timedelta("1D")
        for q in pd.date_range(a, z, freq="QS"): v = V[q - 90 * one:q - one].sum(); L = v[(first <= q - 90 * one) & P.loc[q - one].notna() & (V.loc[q - one] > 0)].sort_values(ascending=False).index[lo:hi]; s.m.loc[q:q + pd.DateOffset(months=3) - one, L] = True
        s.m &= P.notna(); s.F = P.ffill()
    def signal(s, look=20, quiet=20, held=3):
        P = s.P; top = P.shift(1).rolling(look, min_periods=look).max(); new = P > top; first = new & ~(new.shift(1).rolling(quiet, min_periods=1).max().fillna(0) > 0) if quiet else new; ok = pd.DataFrame(True, P.index, P.columns)
        for k in range(1, held + 1): ok &= P.shift(-k) > top
        return (first & ok & s.m), new, top
    def own(s, start=3, keep=5): g = s.F.shift(-start - keep) / s.F.shift(-start) - 1; return g.sub(g.where(s.m).mean(axis=1), axis=0)
def day(sides, start=3, **k): o = []; [o.append(1e4 * x.own(start).where(x.signal(**k)[0]).mean(axis=1)[x.a:min(x.z, x.P.index[-1] - pd.Timedelta(days=start + 5))].dropna()) for x in sides]; return pd.concat(o)
def st(v): v = v.dropna(); u = v.mean(); b = ((v.index - pd.Timestamp("2018-01-01")).days // 14); e = float(((v - u).groupby(b).sum() ** 2).sum() ** .5 / len(v)); return [round(float(u)), round(e), len(v)]
def years(v): return {int(y): st(g) for y, g in v.groupby(v.index.year)}
def both(v): h = v.index.year.isin(HARD); return {"hard": st(v[h]), "others": st(v[~h]), "by year": years(v)}
if __name__ == "__main__":
    S, SV = spot(); Q, QV = F.PC, F.PV; mk = lambda lo, hi: [Side(S, SV, "2018-01-01", "2021-12-31", lo, hi), Side(Q, QV, "2022-01-01", "2026-08-31", lo, hi)]; A = mk(0, 50); out = {"columns": "bps, error, days of signal"}
    v = day(A); out["THE FACT: 5 days from the close of t+3"] = both(v); ny = {q: int(A[0].m.loc[q].sum()) for q in ("2018-01-15", "2018-07-15", "2019-01-15", "2020-01-15")}; out["coins in the list early on"] = ny; t = v.sort_values(); h = v.index.year.isin(HARD); trim = lambda x: st(x.sort_values()[10:-10].sort_index()); out["without the 10 best and 10 worst days: hard, others"] = [trim(v[h]), trim(v[~h])]; out["without the 10 worst of hard; the 10 best of others"] = [st(v[h].sort_values()[10:].sort_index()), st(v[~h].sort_values()[:-10].sort_index())]; out["middle day: hard, others"] = [round(float(v[h].median())), round(float(v[~h].median()))]
    out["one day later (from t+4)"] = both(day(A, 4)); out["from t itself, 5 days (held not known then)"] = both(day(A, 0)); out["the next 10 days instead"] = (lambda w: both(w))(pd.concat([1e4 * x.own(3, 10).where(x.signal()[0]).mean(axis=1)[x.a:min(x.z, x.P.index[-1] - pd.Timedelta("13D"))].dropna() for x in A])); out["a high of 10 days"], out["a high of 40 days"] = both(day(A, look=10, quiet=10)), both(day(A, look=40, quiet=40)); out["first high after 5 days without one"], out["every high"] = both(day(A, quiet=5)), both(day(A, quiet=0)); out["places 51 to 100"] = both(day(mk(50, 100)))
    D, G = [], []
    for x in A:
        sig, new, _ = x.signal(); o = x.own() * 1e4; g = x.F.shift(-3) / x.F.shift(20) - 1; rec = new[::-1].rolling(4, min_periods=1).max()[::-1].fillna(0) + new.rolling(21, min_periods=1).max().fillna(0) > 0; free = x.m & ~rec & g.notna() & o.notna()      # no new high from t-20 to t+3
        for d in sig.index[sig.any(axis=1) & (sig.index >= x.a) & (sig.index <= x.P.index[-1] - pd.Timedelta("8D"))]:
            c = free.columns[free.loc[d]]; e = [k for k in sig.columns[sig.loc[d]] if np.isfinite(o.at[d, k])]
            if not len(c) or not e: continue
            w = [(o.at[d, k], o.at[d, j], g.at[d, k] - g.at[d, j]) for k in e for j in [(g.loc[d, c] - g.at[d, k]).abs().idxmin()] if abs(g.at[d, k] - g.at[d, j]) <= .05]
            if w: D.append((d, *np.mean(w, 0)))
    D = pd.DataFrame(D, columns=["d", "high", "like", "gap"]).set_index("d"); out["against the nearest gain without a high (within 5 points): the high; the like; difference"] = {n: both(z) for n, z in (("high", D.high), ("like", D.like), ("difference", D.high - D.like))}; out["gap of the gains left, points"] = round(100 * float(D.gap.mean()), 1)
    b = ((v.index - pd.Timestamp("2018-01-01")).days // 14).to_numpy(); ub = np.unique(b); yb = {k: v.index[b == k][0].year for k in ub}; sm, ct = v.groupby(b).sum().to_numpy(), v.groupby(b).size().to_numpy(); yy = np.array([yb[k] for k in ub]); Y = np.arange(2018, 2027); rng = np.random.default_rng(8); combos = [np.isin(Y, Y[list(c)]) for c in combinations(range(9), 3)]
    def stat(o): s, c = sm[o], ct[o]; ys, yc = np.array([s[yy == y].sum() for y in Y]), np.array([c[yy == y].sum() for y in Y]); m = ys / yc; hd = np.isin(Y, HARD); gap = lambda k: ys[~k].sum() / yc[~k].sum() - ys[k].sum() / yc[k].sum(); return gap(hd), max(gap(k) for k in combos), m
    g0, b0, m0 = stat(np.arange(len(ub))); R = [stat(rng.permutation(len(ub))) for _ in range(10000)]; out["LUCK, blocks of 14 days dealt among the years"] = {"gap others less hard, seen": round(float(g0)), "as large, hard years named before, of 100": round(100 * float(np.mean([r[0] >= g0 for r in R])), 1), "best split of 3 years against 6, seen": round(float(b0)), "as large by luck, split found after, of 100": round(100 * float(np.mean([r[1] >= b0 for r in R])), 1), "three hard years under 0 and five of the six others above, of 100": round(100 * float(np.mean([(r[2][np.isin(Y, HARD)] < 0).all() and (r[2][~np.isin(Y, HARD)] > 0).sum() >= 5 for r in R])), 1), "any three years under 0 with gap as large, of 100": round(100 * float(np.mean([(np.sort(r[2])[:3] < 0).all() and r[1] >= g0 for r in R])), 1), "swing between years, seen; by luck middle, 95th": [round(float(m0.std())), *[round(float(np.quantile([r[2].std() for r in R], q))) for q in (.5, .95)]], "blocks": len(ub)}
    pd.to_pickle((v, D), C / "fact_high.pkl"); print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
