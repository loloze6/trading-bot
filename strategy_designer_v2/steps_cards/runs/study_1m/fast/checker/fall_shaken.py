"""B26 of the facts register, to break: a shared fall comes back when the market is already shaken at that hour (+3.47 %, 4.7 errors, 39 moments since 2022) and goes on when it was quiet (-0.08, 70).
  CACHE=DIR VENV_PYTHON fall_shaken.py   -> fall_shaken.json      (needs falls_moments.py's prices, falls_more_fetch.py places)
SHAKEN: the mean over coins of (mean |hourly move| of 24 h / of 30 days) at the sign's close, above the middle one of all EARLIER moments (20 at least). Moments: the design session's sign (falls_moments.py), bought one hour later, 24 h, %.
Asked before the result: (1) again; (2) ONE VOTE AN EPISODE (moments under 10 days apart are one), the first moment of an episode alone, the later ones; (3) is it only the SIZE of the fall? the split inside each half of depth (24 h, and in usual days), the rank link
once depth, the last 4 hours, the market's 30 days and the swing of 30 days are taken out; the two halves of the ratio apart (the last day's swing; the 30 days' swing); (4) room: 12, 24, 48 h over 15, 30, 60 days; cut at the third, the middle, two thirds; (5) coins of the time, dead in: moments,
agitation and gain made on them; (6) at Kraken's mark, and the costs of those hours by half; (7) LUCK: gains dealt again among the period's moments, by episode, 20,000 times, for one split and for the best of 27; (8) NEW MOMENTS: coins at places 26 to 75 of the time, whole and without any
moment within 48 h of a design moment; Kraken 2016-06 to 2017-12; falls of half of the coins that never reached two thirds.
BROKEN if since 2022 the gap goes under 1 error with one vote an episode, or on the coins of the time, or if depth explains it; WEAKER if the new moments do not show it.
Why this can't leak: the state is read at the sign's close, cut on earlier moments, bought an hour later; to 2026-08-31."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
from falls_moments import C, DATA, LIVE, gains, h, kraken, member, perps, sign, spot, st
def ratio(P, mem=None, a=24, b=30): r = P.pct_change(fill_method=None).abs(); x = r.rolling(a, min_periods=a - a // 6).mean() / r.rolling(24 * b, min_periods=20 * b).mean(); return (x if mem is None else x.where(mem)).mean(axis=1)
def frame(P, t, mem=None, G=None):
    F = P.ffill(limit=6); m = (lambda x: x if mem is None else x.where(mem)); av = lambda x: m(x).mean(axis=1).reindex(t).to_numpy(); d = pd.DataFrame({"g": 100 * (gains(P, t, mem).mean(axis=1) if G is None else G)}, t); d["a"] = ratio(P, mem).reindex(t); d["depth"] = -100 * av(F / F.shift(24) - 1); d["last4"] = -100 * av(F / F.shift(4) - 1); d["m30"] = 100 * av(F / F.shift(720) - 1); r = P.pct_change(fill_method=None).abs(); d["day swing"] = av(r.rolling(24, min_periods=20).mean()); d["month swing"] = av(r.rolling(720, min_periods=600).mean()); d["usual"] = d.depth / (100 * d["month swing"]); d = d[d.g.notna() & d.a.notna()]
    d["ep"] = (d.index.to_series().diff() > pd.Timedelta("10D")).cumsum().to_numpy(); d["first"] = ~d.ep.duplicated(); d["cut"] = d.a.expanding(20).median().shift(1); return d
def two(d, key="a", cut="cut"):
    d = d[d[cut].notna()]; u, v = d[d[key] > d[cut]].g, d[d[key] <= d[cut]].g
    if len(u) < 3 or len(v) < 3: return {"more, less": [len(u), len(v)]}
    e = (u.var() / len(u) + v.var() / len(v)) ** .5; f = lambda x: [len(x), round(float(x.mean()), 2), round(float(x.std() / len(x) ** .5), 2), int((x > 0).sum())]; return {"more": f(u), "less": f(v), "gap, errors": [round(float(u.mean() - v.mean()), 2), round(float((u.mean() - v.mean()) / e), 1)]}
def votes(d):
    d = d[d.cut.notna()].copy(); d["m"] = d.a > d.cut; return two(d.groupby(["ep", "m"]).g.mean().reset_index().assign(a=lambda x: x.m.astype(float), cut=.5))
def rest(d, x):
    r = lambda c: d[c].rank().to_numpy() - (len(d) + 1) / 2; Z = np.column_stack([np.ones(len(d))] + [r(c) for c in x]); q = lambda v: v - Z @ np.linalg.lstsq(Z, v, rcond=None)[0]; a, g = q(r("a")), q(r("g")); k = float(np.corrcoef(a, g)[0, 1]); return [round(k, 2), round(k * ((len(d) - 2 - len(x)) / (1 - k * k)) ** .5, 1)]
ER = {"2018-21": ("2018", "2021"), "2022-26": ("2022", "2026")}; each = lambda d, f: {e: f(d[a:b]) for e, (a, b) in ER.items()}
if __name__ == "__main__":
    out = {"columns": "moments, mean %, error, up"}; K = kraken(); t, _ = sign(K); d = frame(K, t); out["(1) again"] = each(d, two); out["(1) by year since 2022"] = {y: two(d.loc[str(y)]) for y in range(2022, 2027)}
    out["(2) one vote an episode"] = each(d, votes); out["(2) episodes"] = each(d, lambda x: int(x.ep.nunique())); out["(2) the first moment of each episode"] = each(d, lambda x: two(x[x["first"]])); out["(2) the later ones"] = each(d, lambda x: two(x[~x["first"]])); f = lambda x: st(x.g / 100); out["(2) first moments, later ones, whatever the state"] = each(d, lambda x: [f(x[x["first"]]), f(x[~x["first"]])])
    out["(3) links with the gain (rank, errors)"] = each(d, lambda x: {k: (lambda r: [round(r, 2), round(r * ((len(x) - 2) / (1 - r * r)) ** .5, 1)])(float(x[k].corr(x.g, method="spearman"))) for k in ("a", "depth", "usual", "last4", "m30", "day swing", "month swing")}); out["(3) links of agitation with depth, usual, day swing"] = each(d, lambda x: [round(float(x.a.corr(x[k], method="spearman")), 2) for k in ("depth", "usual", "day swing")])
    out["(3) agitation's link once taken out: depth; usual days; depth, last 4 h, market 30 d; month swing"] = each(d, lambda x: [rest(x, ["depth"]), rest(x, ["usual"]), rest(x, ["depth", "last4", "m30"]), rest(x, ["month swing"])]); out["(3) split inside the shallower, the deeper half"] = each(d, lambda x: [two(x[x.depth <= x.depth.median()]), two(x[x.depth > x.depth.median()])])
    dd = d.assign(c2=d.depth.expanding(20).median().shift(1), c3=d.usual.expanding(20).median().shift(1), c4=d["day swing"].expanding(20).median().shift(1)); out["(3) the same split on depth; on usual days; on the last day's swing alone"] = each(dd, lambda x: [two(x, "depth", "c2"), two(x, "usual", "c3"), two(x, "day swing", "c4")])
    rm = {}
    for a in (12, 24, 48):
        for b in (15, 30, 60): z = d.assign(a=ratio(K, None, a, b).reindex(d.index)); z["cut"] = z.a.expanding(20).median().shift(1); rm[f"{a} h over {b} d"] = [two(z[x:y]).get("gap, errors") for x, y in ER.values()]
    out["(4) room, gap and errors 2018-21, 2022-26"] = rm; out["(4) cut at the third, two thirds"] = {q: [two(d.assign(cut=d.a.expanding(20).quantile(v).shift(1))[x:y]) for x, y in ER.values()] for q, v in (("third", 1 / 3), ("two thirds", 2 / 3))}
    S, V = spot(); Q = perps(); L75 = {q: [p[:-4] for p in v] for q, v in json.loads((C / "lists_q75.json").read_text()).items()}; first = S.apply(pd.Series.first_valid_index); LS = {}
    for q in pd.date_range("2018-01-01", "2021-10-01", freq="QS"): v = V[q - pd.Timedelta("90D"):q - pd.Timedelta("1D")].sum(); LS[str(q.date())] = list(v[(first <= q - pd.Timedelta("90D")) & (V.loc[q - pd.Timedelta("1D")] > 0)].sort_values(ascending=False).index)[:75]
    def both(lo, hi, share=.67):
        o, T = [], []
        for P, LL, a, b in ((S, LS, "2018-01", "2021-12-29"), (Q, L75, "2022-01", "2026-08-30")): m = member(P, {q: v[lo:hi] for q, v in LL.items()}); k, f = sign(P, m, share, start=a); k = k[(k >= a) & (k <= b)]; o.append(frame(P, k, m)); T.append(f)
        z = pd.concat(o); z["ep"] = (z.index.to_series().diff() > pd.Timedelta("10D")).cumsum().to_numpy(); z["first"] = ~z.ep.duplicated(); z["cut"] = z.a.expanding(20).median().shift(1); return z, T
    w, ft = both(0, 25); out["(5) COINS OF THE TIME, dead in"] = each(w, two); out["(5) one vote an episode"] = each(w, votes); out["(5) by year since 2022"] = {y: two(w.loc[str(y)]) for y in range(2022, 2027)}; out["(5) agitation's link; once depth is out"] = each(w, lambda x: [rest(x, []), rest(x, ["depth"])]); T_ = pd.concat([gains(S, t[t < "2021-12-30"], member(S, {q: v[:25] for q, v in LS.items()})).mean(axis=1), gains(Q, t[t >= "2022"], member(Q, {q: v[:25] for q, v in L75.items()})).mean(axis=1)]); out["(5) the design moments and state, paid on the coins of the time"] = each(d.assign(g=100 * T_.reindex(d.index)), two)
    MK = pd.DataFrame({f.stem: pd.read_pickle(f).close for f in (C / "mark").glob("*.pkl") if f.stem in LIVE}).asfreq("h"); mk = 100 * gains(MK, d.index[d.index >= "2022-04"]).mean(axis=1); out["(6) at Kraken's mark"] = two(d["2022-04":].assign(g=mk)); import falls_costs as FC; c = []
    for u, wh, cn, T0 in FC.J:
        g = FC.D / f"{cn}_{T0}.json"; r = json.loads(g.read_text()) if g.exists() else None
        if r and u in d.index and np.isfinite(r["250"]): c.append((d.a[u] > d.cut[u], wh, r["250"], FC.num(FC.B[str(u.year)])[cn]))
    c = pd.DataFrame(c, columns=["more", "w", "x", "y"]); out["(6) cost a side of those hours, 250 USD, bps: then, the year's, books"] = {f"{'more' if m else 'less'} shaken, {'buying' if wd == 'in' else 'selling'}": [round(float(z.x.mean()), 1), round(float(z.y.mean()), 1), len(z)] for (m, wd), z in c.groupby(["more", "w"])}
    rng = np.random.default_rng(5); lk = {}
    for e, (a, b) in ER.items():
        x = d[a:b]; x = x[x.cut.notna()]; m = (x.a > x.cut).to_numpy(); g = x.g.to_numpy(); tq = lambda mm: (g[mm].mean() - g[~mm].mean()) / (g[mm].var(ddof=1) / mm.sum() + g[~mm].var(ddof=1) / (~mm).sum()) ** .5; s0 = tq(m); eps = x.ep.to_numpy(); ue = np.unique(eps); blocks = [m[eps == i] for i in ue]; res = []
        for _ in range(20000): res.append(tq(np.concatenate([blocks[i] for i in rng.permutation(len(blocks))])))
        res = np.array(res); p = float((res >= s0).mean()); lk[e] = {"errors seen": round(float(s0), 1), "one split, of 100": round(100 * p, 2), "best of 27 (either way), of 100": round(100 * (1 - (1 - float((np.abs(res) >= s0).mean())) ** 27), 1)}
    out["(7) luck, states dealt again by episode"] = lk
    p2, fp = both(25, 75); out["(8) places 26 to 75 of the time"] = each(p2, two); near = np.array([np.abs((t - x) / h(1)).min() <= 48 for x in p2.index]); out["(8) of them, over 48 h from any design moment"] = each(p2[~near], two) | {"both periods": two(p2[~near])}
    hf, _ = both(0, 25, .5); near = np.array([np.abs((t - x) / h(1)).min() <= 48 for x in hf.index]); out["(8) falls of half of the coins, over 48 h from any design moment"] = each(hf[~near], two) | {"both periods": two(hf[~near])}
    KO = {}
    for f_ in DATA.glob("kraken_*USD_1h.csv"):
        cn = f_.name[7:-10]
        if cn in ("ICP", "CVX", "QNT", "MANA", "PAXG"): continue
        x = pd.read_csv(f_, usecols=["timestamp", "close"]); s = pd.Series(x.close.to_numpy(), pd.to_datetime(x.timestamp)); s = s[~s.index.duplicated()]["2015":"2017-12-31"]
        if len(s) > 3000: KO[cn] = s
    KO = pd.DataFrame(KO).asfreq("h").ffill(limit=6); k, _ = sign(KO, None, .67, start="2016-01"); k = k[k < "2017-12-30"]; o = frame(KO, k) if len(k) > 5 else None; out["(8) Kraken 2016 to 2017"] = {"coins": list(KO), "moments": len(k), "cut at its own middle (known after)": two(o.assign(cut=o.a.median())) if o is not None else None, "link": rest(o, []) if o is not None and len(o) > 8 else None}
    print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
