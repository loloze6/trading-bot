"""A38, second count, written AFTER fact_high.py's figures and after reading failed_rise/look.py: there a high is new when none came in the 3 days before (fact_high.py: 20), it holds when no close is UNDER the level, perpetuals serve from 2021, and stocks, funds and metals are no coins
(my first lists of 2026 held some: a fault of mine). Same tests, own code, on that definition; and my first definition on the cleaned lists.   CACHE=DIR VENV_PYTHON fact_high2.py   -> fact_high2.json   (not_coins.json: the names in look.py that are no coins)
Why this can't leak: as fact_high.py."""
import json, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
import fact_high as H, fact_season as F
from fact_hot import C
from moving_lists import base
from itertools import combinations
BAD = set(json.loads((Path(__file__).with_name("not_coins.json")).read_text())); ix = pd.date_range("2020-06-01", "2026-08-31"); X = {p: x for p, x in F.X.items() if base(p) not in BAD}; PC = pd.DataFrame({p: x.close.reindex(ix) for p, x in X.items()}).astype(float); PV = pd.DataFrame({p: x.dollars.reindex(ix) for p, x in X.items()}).fillna(0.); S, SV = H.spot(); HARD = H.HARD
class Side(H.Side):
    def signal(s, look=20, quiet=3, held=3):
        top = s.P.shift(1).rolling(look, min_periods=look).max(); new = s.P > top; f = new & ~(new.shift(1).rolling(quiet, min_periods=1).max().fillna(0) > 0) if quiet else new; ok = pd.DataFrame(True, s.P.index, s.P.columns)
        for k in range(1, held + 1): ok &= ~(s.P.shift(-k) < top) & s.P.shift(-k).notna()
        return (f & ok & s.m), new, top
mk = lambda lo=0, hi=50: [Side(S, SV, "2018-01-01", "2020-12-31", lo, hi), Side(PC, PV, "2021-01-01", "2026-08-31", lo, hi)]
def luck(v):
    b = ((v.index - pd.Timestamp("2018-01-01")).days // 14).to_numpy(); ub = np.unique(b); sm, ct = v.groupby(b).sum().to_numpy(), v.groupby(b).size().to_numpy(); yy = np.array([v.index[b == k][0].year for k in ub]); Y = np.arange(2018, 2027); hd = np.isin(Y, HARD); K = np.array([np.isin(Y, Y[list(c)]) for c in combinations(range(9), 3)]); rng = np.random.default_rng(8)
    def stat(o): s, c = sm[o], ct[o]; ys, yc = np.array([s[yy == y].sum() for y in Y]), np.array([c[yy == y].sum() for y in Y]); g = lambda k: ys[~k].sum() / yc[~k].sum() - ys[k].sum() / yc[k].sum(); return g(hd), max(g(k) for k in K), ys / yc
    g0, b0, m0 = stat(np.arange(len(ub))); R = [stat(rng.permutation(len(ub))) for _ in range(10000)]; pc = lambda x: round(100 * float(np.mean(x)), 1); order = np.sort(m0)
    return {"gap, others less hard": round(float(g0)), "as large, these 3 years named before, of 100": pc([r[0] >= g0 for r in R]), "as large for SOME 3 years of 9, named after, of 100": pc([r[1] >= g0 for r in R]), "best 3 against 6 seen; as large by luck, of 100": [round(float(b0)), pc([r[1] >= b0 for r in R])], "swing between the years; by luck middle, 95th": [round(float(m0.std())), *[round(float(np.quantile([r[2].std() for r in R], q))) for q in (.5, .95)]], "as large a swing, of 100": pc([r[2].std() >= m0.std() for r in R])}
if __name__ == "__main__":
    A = mk(); v = H.day(A); h = v.index.year.isin(HARD); out = {"columns": "bps, error, days of signal", "THEIR DEFINITION, my code": H.both(v), "cases": int(sum(x.signal()[0][x.a:x.z].sum().sum() for x in A))}; out["my first definition (none in 20 days), cleaned lists"] = H.both(H.day(A, quiet=20))
    trim = lambda x: H.st(x.sort_values()[10:-10].sort_index()); out["without the 10 best AND 10 worst days: hard, others"] = [trim(v[h]), trim(v[~h])]; out["hard without its 10 worst; others without their 10 best"] = [H.st(v[h].sort_values()[10:].sort_index()), H.st(v[~h].sort_values()[:-10].sort_index())]; out["2026 without its 5 worst days"] = H.st(v["2026"].sort_values()[5:].sort_index()); out["hard without 2026"] = H.st(v[v.index.year.isin((2022, 2025))]); out["middle day: hard, others"] = [round(float(v[h].median())), round(float(v[~h].median()))]
    out["one day later"] = H.both(H.day(A, 4)); out["from the high itself (not known then)"] = H.both(H.day(A, 0)); B = mk(50, 100); out["places 51 to 100"] = H.both(H.day(B)); out["places 1 to 25; 26 to 50"] = [H.both(H.day(mk(0, 25))), H.both(H.day(mk(25, 50)))]; out["a high of 10 days"], out["a high of 40 days"] = H.both(H.day(A, look=10)), H.both(H.day(A, look=40)); out["none in 5, 10 days before; every high"] = [H.both(H.day(A, quiet=q)) for q in (5, 10, 0)]; out["held 2, 5 days (from then)"] = [H.both(H.day(A, start=k, held=k)) for k in (2, 5)]
    room = [H.both(H.day(A, start=k, look=l, quiet=q, held=k)) for l in (10, 15, 20, 30, 40) for q in (0, 3, 5, 10, 20) for k in (2, 3, 5)]; g = np.array([(r["hard"][0], r["hard"][0] / r["hard"][1], r["others"][0], r["others"][0] / r["others"][1], r["others"][0] - r["hard"][0], sum(r["by year"][y][0] < 0 for y in HARD)) for r in room]); out["75 neighbours (10 to 40 days, none in 0 to 20, held 2, 3, 5): hard under 0, of 100; at 2 errors; others above 0; at 2 errors; middle hard, others; the 3 hard years all under 0"] = [round(100 * float(np.mean(x))) for x in (g[:, 0] < 0, g[:, 1] <= -2, g[:, 2] > 0, g[:, 3] >= 2)] + [round(float(np.median(g[:, 0]))), round(float(np.median(g[:, 2]))), round(100 * float(np.mean(g[:, 5] == 3)))]
    D = []
    for x in A:
        sig, new, _ = x.signal(); o = x.own() * 1e4; g20 = x.P / x.F.shift(20) - 1; g23 = x.F.shift(-3) / x.F.shift(20) - 1; r5 = new.rolling(6, min_periods=1).max().fillna(0) > 0; r3 = r5 | (new[::-1].rolling(4, min_periods=1).max()[::-1].fillna(0) > 0)
        for d in sig.index[sig.any(axis=1) & (sig.index >= x.a) & (sig.index <= min(x.z, x.P.index[-1] - pd.Timedelta("8D")))]:
            for k in sig.columns[sig.loc[d]]:
                if not np.isfinite(o.at[d, k]): continue
                row = [d, o.at[d, k]]
                for z, bad in ((g20, r5), (g23, r3)): c = x.m.columns[(x.m.loc[d] & ~bad.loc[d] & z.loc[d].notna() & o.loc[d].notna()).to_numpy()]; j = (z.loc[d, c] - z.at[d, k]).abs().idxmin() if len(c) else None; row += [o.at[d, j], z.at[d, k] - z.at[d, j]] if j else [np.nan, np.nan]
                D.append(row)
    D = pd.DataFrame(D, columns=["d", "high", "t20", "g20", "t23", "g23"]); f = lambda q, col: H.both(q.groupby("d")[col].mean().dropna())
    for n, t, g_ in (("20-day gain on the day of the high", "t20", "g20"), ("23-day gain when the holding is known, no high since", "t23", "g23")):
        q = D[D[t].notna()].assign(x=lambda z: z.high - z[t]); near = q[q[g_].abs() <= .05]; out[f"nearest {n}: the like; the high less the like"] = [f(q, t), f(q, "x")]; out[f"  gap of the gains, middle, points; only those within 5 points: cases of all; the high; the like; difference"] = [round(100 * float(q[g_].median()), 1), [len(near), len(q)], f(near, "high"), f(near, t), f(near, "x")]
    out["LUCK, blocks of 14 days dealt among the years"] = luck(v); print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
