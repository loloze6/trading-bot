"""Dig 2, fourteenth look: which rises in agitation went on, which came back, and what was known at the time that differs?   VENV_PYTHON calm/goon.py count|differ|moments   -> calm/tables/goon_*.csv
Written before looking. HOT = a coin agitated (look1.py) and up over 30 days, read at midnight UTC. STRETCH = begins on the first hot midnight after 5 days without one. Coins begin together, so the count that matters is of WEEKS in which stretches begin; all errors are from weeks.
WENT ON = what the coin gives from one hour after that midnight over 1 day and over 5 days (whether it is still hot or not), in bps and in its usual moves (its mean |hourly move| of 30 days x the root of the hours; held within 5).
COUNT: by year: stretches, weeks, share that went on, mean, middle; how much the best tenth of weeks makes; beside, the same for coins that turn up over 30 days WITHOUT agitation.
DIFFER: rank link of what is known at that midnight with the next 1 and 5 days:
 days since the 30-day low (age of the rise); share of the 30-day move made in the last 3 days (how fast); 30-day move in usual moves; distance under the 30-day high; last day's move; how alike the coins moved (5 days); bitcoin's 30-day move less the average coin's; the average coin's 30-day move; share of coins hot; dollars traded 5 / 30 days; funding of 5 days; open contracts, change over 5 days (from 2022); straightness of the last 10 days; swing 10 / 90 days. 14 things.
 And the 20 signals of dig `rise` (rise/share, from 2022), at the same midnight.
 Two readings: at the BEGINNING of stretches, and at EVERY hot midnight (more cases, same weeks).
 MARK: same sign in 2018-21 and 2022-26 with 2 errors in both, one of the two readings; then the JUDGE, once: the 25 most traded at the time on Binance spot less ours, 2018-09 to 2021: same sign and 2 errors. The 20 signals have no 2018-21: they need 3 errors and one sign in 4 of the years that hold 5 weeks; they stay "seen, not judged".
 LUCK: each week's sign drawn at random, 200 times: how many cells pass 2 errors; how many pass the mark.
MOMENTS: the ready table of look8 with the 20 signals: at calm hours when much is traded or just before 00 and 13 UTC, against other calm hours, next 24 h.
EXPECTED: 40 to 60 weeks a period; went on 52 of 100; the mean made by few weeks; age and how fast say nothing; the average coin's 30-day move and alikeness say a little; nothing passes the judge. 2022 and 2025-26 differ by luck of few weeks.
Why this can't leak: all is read at closes up to midnight, the gain starts one hour later; the signals file is stamped by the hour it may be used from."""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from pathlib import Path
import look1 as L, fast
from look1 import T, HERE, YS
from look4 import save
from look5 import ratio
SIG = HERE.parent / "rise/share/market_signals.csv.gz"; rng = np.random.default_rng(3); YR = {"2018-21": range(2019, 2022), "2022-26": YS}
def prices(g):
    M = None
    if g == "2018-21": P = fast.panel("1h"); H, V, sp = P["close"], P["close"] * P["volume"], ("2018-07-01", "2021-12-25")
    elif g == "2022-26": C = L.closes(); H = C[C.index.minute == 45]; H.index = H.index - pd.Timedelta("45min"); V = L.closes("value").resample("h").sum(min_count=1); sp = ("2022-01-01", "2026-08-25")
    else: sys.path.insert(0, str(HERE.parent / "scales")); import at_the_time as AT; px = AT.merged("1h"); o = [c for c in px["close"] if c not in px["ours"]]; M = AT.members(px, "1h")[o]; H, V, sp = px["close"][o], px["value"][o], ("2018-09-01", "2021-12-25")
    return H, V, M, sp
def cases(g):
    H, V, M, (a, b) = prices(g); r = np.log(H).diff(); r = r.where(r.abs() < 1.5); ab = H.pct_change(fill_method=None).abs(); u = ab.rolling(720, min_periods=600).mean(); q = ab.rolling(24, min_periods=20).mean() / u; qm = q if M is None else q.where(M); hi = L.limits(qm, .8); k = H.index.hour == 23; mid = lambda z: z[k].pipe(lambda x: x.set_axis(x.index.normalize() + pd.Timedelta("1D"))); D = mid(np.log(H)); ag = mid(qm.gt(hi, axis=0)); ok = mid(qm).notna(); ds = D.index
    m30 = D - D.shift(30); hot = ag & (m30 > 0); up = ~ag & ok & (m30 > 0); st = lambda z: z & (z.shift(1).rolling(5, min_periods=1).max().fillna(0) == 0); U = mid(u); s, A = r.groupby(r.index.normalize()).sum(), r.abs().groupby(r.index.normalize()).sum(); s.index, A.index = s.index + pd.Timedelta("1D"), A.index + pd.Timedelta("1D"); s, A = s.reindex(ds), A.reindex(ds); av = r.where(M) if M is not None else r; am = av.mean(axis=1); am30 = am.rolling(720).sum(); one = lambda z: pd.DataFrame({c: z for c in D}); x2 = lambda z: (z ** 2).rolling(120).mean(); al = mid(x2(am) / (av ** 2).mean(axis=1).rolling(120).mean()); d30 = mid(am30); Hs = H.shift(-1)
    btc = D["BTC"] - D["BTC"].shift(30) if "BTC" in D else (lambda p: mid(np.log(p)).pipe(lambda z: z - z.shift(30)).reindex(ds))(fast.panel("1h")["close"]["BTC"].reindex(H.index)); Vd = V.resample("D").sum(min_count=20); Vd.index += pd.Timedelta("1D"); Vd = Vd.reindex(ds); W = D.rolling(31, min_periods=28); low = W.apply(lambda v: len(v) - 1 - np.argmin(v), raw=True)
    K = {"days since the 30-day low": low, "share made in the last 3 days": ((D - D.shift(3)) / m30).clip(-3, 3), "30-day move in usual moves": m30 / (U * 720 ** .5), "distance under the 30-day high": D - W.max(), "last day's move": (D - D.shift(1)) / U, "how alike": one(al), "bitcoin less the average coin, 30 days": one(btc - d30), "average coin's 30-day move": one(d30), "share of coins hot": one((hot.sum(axis=1) / ok.sum(axis=1))), "dollars 5 / 30 days": Vd.rolling(5).mean() / Vd.rolling(30, min_periods=25).mean(), "straightness of 10 days": s.rolling(10).sum().abs() / A.rolling(10).sum(), "swing 10 / 90 days": A.rolling(10).mean() / A.rolling(90, min_periods=70).mean()}
    if g != "others": fu = fast.cs.funding(pd.date_range(ds[0], ds[-1]), list(D.columns)); fu.index.name = None; K["funding, 5 days"] = fu.rolling(5).mean().shift(1).reindex(ds)
    if g == "2022-26": O = pd.DataFrame({c: pd.read_pickle(Path.home() / f"perp_15m/open/{c}.pkl").coins for c in D}); O.index += pd.Timedelta("1D"); O = np.log(O.where(O > 0)).reindex(ds); K["open contracts, 5 days"] = O - O.shift(5); G = pd.read_csv(SIG, index_col=0, parse_dates=True); K |= {f"rise: {c}": one(G[c].reindex(ds)) for c in G if c != "hot"}
    Y = {}
    for n in (1, 5): x = mid(H.shift(-(24 * n + 1)) / Hs - 1); Y[f"bps {n}"] = 1e4 * x; Y[f"usual {n}"] = (x / (U * (24 * n) ** .5)).clip(-5, 5)
    f = lambda sel: pd.concat([v.where(sel)[a:b].stack().rename(n) for n, v in (Y | K).items()], axis=1).loc[lambda t: t["bps 5"].notna()]
    return f(st(hot)), f(hot), f(st(up)), list(K)
wk = lambda t: t.index.get_level_values(0).to_period("W"); yr = lambda t: t.index.get_level_values(0).year
def count():
    R = []
    for g in ("2018-21", "2022-26", "others"):
        S, E, Q, _ = cases(g)
        for lab, t in (("agitated and up: beginnings", S), ("agitated and up: every midnight", E), ("up, not agitated: beginnings", Q)):
            for y in ("all", *YR.get(g, YR["2018-21"])):
                z = t if y == "all" else t[yr(t) == y]
                if len(z) < 5: continue
                w = z["bps 5"].groupby(wk(z)).agg(["sum", "size"]); r = {"coins, years": g, "cases": lab, "year": y, "number": len(z), "weeks": len(w)}
                for n in (1, 5): u, e = ratio(z[f"bps {n}"], pd.Series(1., z.index), wk(z)); r |= {f"{n} d: mean bps (errors)": f"{u:.0f} ({u / e:+.1f})", f"{n} d: middle": round(z[f"bps {n}"].median()), f"{n} d: went on %": round(100 * (z[f"bps {n}"] > 0).mean())}
                r["weeks up %"] = round(100 * float((w["sum"] > 0).mean())); r["mean without the 3 best weeks, 5 d"] = round(float((lambda v: v["sum"].sum() / v["size"].sum())(w.sort_values("sum").iloc[:-3]))) if len(w) > 6 else None; R.append(r)
    save(R, "goon_count")
def link(z, k, y):
    t = z[[k, y]].dropna()
    if len(t) < 30: return None
    rk = lambda v: (v.rank(pct=True) - .5) * 12 ** .5; v = rk(t[k]) * rk(t[y]); d = pd.DataFrame({"s": v, "w": 1.}).groupby(wk(t)).sum(); u = d.s.sum() / d.w.sum(); e = float(((d.s - u * d.w) ** 2).sum() ** .5 / d.w.sum()); return float(u), float(u / e), d
def differ():
    G = {g: cases(g) for g in ("2018-21", "2022-26")}; R = []; keep = {}
    for i, rd in ((0, "beginnings"), (1, "every midnight")):
        for y in ("usual 1", "usual 5"):
            for k in G["2022-26"][3]:
                r = {"read at": rd, "next": y.split()[1] + " d", "known": k}
                for g in G:
                    t = link(G[g][i], k, y) if k in G[g][3] else None; r[f"{g} link"], r[f"{g} errors"] = (round(t[0], 3), round(t[1], 1)) if t else (None, None)
                    if t: keep[rd, y, k, g] = t
                z = G["2022-26"][i]; v = {q: link(z[yr(z) == q], k, y) for q in YS}; r |= {str(q): None if v[q] is None or len(v[q][2]) < 5 else round(v[q][0], 2) for q in YS}; R.append(r)
    O = pd.DataFrame(R); a, b = O["2018-21 errors"].astype(float), O["2022-26 errors"].astype(float); O["MARK"] = (a.abs() >= 2) & (b.abs() >= 2) & (np.sign(a) == np.sign(b)); sg = O[[str(y) for y in YS]].apply(lambda c: np.sign(c.astype(float))); O["rise, 3 errors"] = O.known.str.startswith("rise") & (b.abs() >= 3) & (sg.eq(np.sign(b), axis=0).sum(axis=1) >= 4)
    lu, lm = [], []
    for _ in range(200):
        c = {}; f = {g: {} for g in G}
        for q, (_, _, d) in keep.items():
            m = f[q[3]]; x = d.s.to_numpy() * np.array([m.setdefault(w, rng.choice([-1, 1])) for w in d.index]); u = x.sum() / d.w.sum(); c[q] = u / (((x - u * d.w) ** 2).sum() ** .5 / d.w.sum())
        for g in G: lu.append((g, sum(abs(v) >= 2 for q, v in c.items() if q[3] == g)))
        lm.append(sum(abs(c[q]) >= 2 and abs(c.get((*q[:3], "2022-26"), 0)) >= 2 and c[q] * c[(*q[:3], "2022-26")] > 0 for q in c if q[3] == "2018-21"))
    for g, z in (("2018-21", a), ("2022-26", b)): n = [v for h, v in lu if h == g]; print(g, "cells", int(z.notna().sum()), "at 2 errors", int((z.abs() >= 2).sum()), "| luck middle, 95th", int(np.median(n)), int(np.quantile(n, .95)))
    print("passing the mark", int(O.MARK.sum()), "| luck: mean", round(np.mean(lm), 2), "95th", int(np.quantile(lm, .95)))
    P = O[O.MARK]; J = cases("others") if len(P) else None
    for i, p in P.iterrows(): t = link(J[0 if p["read at"] == "beginnings" else 1], p.known, "usual " + p.next[0]) if p.known in J[3] else None; O.loc[i, "JUDGE link (errors)"] = f"{t[0]:+.3f} ({t[1]:+.1f})" if t else "no data"
    O.to_csv(T / "goon_differ.csv", index=False); print(O[(a.abs() >= 2) | (b.abs() >= 2)].to_string())
def moments():
    import look2 as M; C, H, S, q, V, K = M.hourly(); G = pd.read_csv(SIG, index_col=0, parse_dates=True).drop(columns="hot"); G.index = G.index - pd.Timedelta("1h"); G = G.reindex(H.index); v6 = V.rolling(6).mean() / V.rolling(720, min_periods=600).mean(); busy = v6.gt(L.limits(v6.where(S == 0), .8), axis=0); pos = C.index.get_indexer(H.index + pd.Timedelta("45min")); u = H.pct_change(fill_method=None).abs().rolling(720, min_periods=600).mean(); x = (pd.DataFrame((C.shift(-97) / C.shift(-1) - 1).to_numpy()[pos], H.index, H.columns) / u).clip(-73, 73); calm = (S == 0) & (H.index >= "2022")[:, None] & x.notna(); hr = pd.DataFrame({c: np.isin(H.index.hour, (12, 23)) for c in H}, H.index); R = []
    for n in G:
        g = pd.DataFrame({c: G[n] for c in H}); r = {"signal": n}
        for lab, on in (("much traded", busy), ("12 or 23 UTC", hr)):
            t = []
            for k in (calm & on, calm & ~on): z = g.where(k); rk = (z.rank(pct=True) - .5) * 12 ** .5; xr = x.where(k & z.notna()); v = rk * xr / xr.stack().std(); t.append(ratio(v.sum(axis=1), v.notna().sum(axis=1), v.index.to_period("W")))
            r |= {f"{lab}: link (errors)": f"{t[0][0]:+.3f} ({t[0][0] / t[0][1]:+.1f})", f"{lab}: the rest": f"{t[1][0]:+.3f} ({t[1][0] / t[1][1]:+.1f})", f"{lab}: difference, errors": round((t[0][0] - t[1][0]) / (t[0][1] ** 2 + t[1][1] ** 2) ** .5, 1)}
        R.append(r)
    save(R, "goon_moments")
if __name__ == "__main__": pd.set_option("display.width", 260); globals()[sys.argv[1]]()
