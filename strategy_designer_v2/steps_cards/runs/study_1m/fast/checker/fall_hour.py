"""B19 of the facts register, rebuilt: when two thirds of the coins have fallen by one usual day, bought 1 hour later and kept 24 hours: +130 bps (2.7 errors) on 105 falls since 2022, +314 (3.6) on 64 in 2018-21; a day later +16 and +32.
  CACHE=DIR VENV_PYTHON fall_hour.py find|fetch|read   -> fall_hour.json      (needs falls_more_fetch.py quarter, facts_fetch.py hourly, fetch_all_15m.py; CACHE/curve2_falls.csv: the study's list)
UNDER ITS LINE: a coin agitated at the last closed hour (24 h of hourly moves over 30 days, highest fifth of the 365 days before the month) and down over 24 hours by more than its usual day (middle |daily move| of its 30 days before midnight). A FALL: 2/3 of the coins
(8 at least) under their line, none in the 24 h before; counted at each QUARTER of an hour here, and their minute checked on Binance's one-minute candles for 25 falls drawn (seed 3). Bought: the coins under their line, equal parts.
Asked before the result: (1) theirs again; (2) the delay; (3) THE 25 MOST TRADED OF THE TIME, dead in, sign and gain on them; none of ours; theirs paid on them; (4) Kraken's mark a minute after; (5) costs of those hours, 2 coins a fall at the buying and the selling hour, from 30 falls drawn (seed 9);
(6) room: 1/2, 0.6, 2/3, 3/4, 0.9 of the coins; 0.5, 0.75, 1, 1.25, 1.5, 2 usual days; without asking for agitation; 12, 24, 48, 72 h apart; a usual day of 15, 60 days; (7) the plain moment beside it: any shared fall without the usual day.
HOLDS if above an ordinary day by 2 errors since 2022 and in 2018-21 on the coins of the time; more weakly if above only.
Why this can't leak: state, usual day and share use closed hours, days and quarters; bought later; to 2026-08-31; the 4 final coins are not in the files."""
import json, random, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from candle_check import get
from falls_moments import C, h, st
from fact_hot import binance, limit
from moving_fetch import OURS, rows
Q15 = pd.Timedelta("15min"); D8 = {"15 min": 1, "1 h": 4, "2 h": 8, "4 h": 16, "8 h": 32, "12 h": 48, "24 h": 96}; ERA = {"2018-21": ("2018-09", "2021-12-28"), "2022-26": ("2022-01-31", "2026-08-29")}
def new15(names): return pd.DataFrame({p: pd.read_pickle(C / "q15" / f"{p}USDT.pkl").astype(float) for p in names if (C / "q15" / f"{p}USDT.pkl").exists()}).asfreq("15min").ffill(limit=4)
def old15(names=None):
    d = {}
    for f in (C / "all15").glob("*USDT.pkl"):
        p = f.stem[:-4]
        if names is None or p in names: x = pd.read_pickle(f).close; d[p] = x.astype("float32") if len(x) > 8000 else None
    return pd.DataFrame({k: v for k, v in d.items() if v is not None}).asfreq("15min").ffill(limit=4)
class Falls:
    """rows are stamped by the quarter's START; a figure of row t is known at t + 15 min"""
    def __init__(s, P, H=None, mem=None, usual=30):
        s.P, s.mem = P, mem; H = P[P.index.minute == 45].set_axis(P.index[P.index.minute == 45].floor("h")) if H is None else H; a = H.pct_change(fill_method=None).abs(); q = a.rolling(24, min_periods=20).mean() / a.rolling(720, min_periods=600).mean(); day = H[H.index.hour == 23]; U = day.pct_change(fill_method=None).abs().rolling(usual, min_periods=usual * 2 // 3).median()
        mh = None if mem is None else mem.reindex(q.index, method="ffill").fillna(False).astype(bool); q = q if mh is None else q.where(mh); s.hot = q.gt(pd.Series(limit(q, .8), q.index), axis=0); put = lambda z, lag: z.reindex(P.columns, axis=1).set_axis(z.index + lag).reindex(P.index, method="ffill")
        s.ag = put(s.hot.astype(float), h(1)) > 0; s.known = put(q.notna().astype(float), h(1)) > 0; s.U = put(U, h(1)); s.mv = P / P.shift(96) - 1
    def find(s, share=2 / 3, days=1., apart=24, agit=True, a="2018", z="2027"):
        u = (s.mv < -days * s.U) & (s.ag if agit else True); live = s.known & s.mv.notna() & s.U.notna()
        if s.mem is not None: u &= s.mem; live &= s.mem
        n = live.sum(axis=1); f = (u & live).sum(axis=1) / n.where(n >= 8); on = f.index[(f >= share).to_numpy()]; t = on[np.r_[True, np.diff(on.values) > np.timedelta64(apart * 60, "m")]] if len(on) else on; t = t[(t >= a) & (t <= z)]; return t, u & live, live
    def gain(s, t, who, d=4, keep=96): F = s.P.ffill(); a = F.reindex(t + d * Q15).to_numpy(); b = F.reindex(t + (d + keep) * Q15).to_numpy(); return pd.DataFrame(np.where(who.reindex(t).to_numpy(bool), b / a - 1, np.nan), t, s.P.columns)
def show(g): return {e: st(g[a:z]) for e, (a, z) in ERA.items()}
def by(g): return {int(y): st(x) for y, x in g.groupby(g.index.year)}
def lists():
    L = json.loads((C / "lists_q75.json").read_text()); L = {q: [p[:-4] for p in v[:25]] for q, v in L.items()}; import fact_season; from falls_moments import spot
    S, V = spot(); first = S.apply(pd.Series.first_valid_index); O = {}
    for q in pd.date_range("2018-04-01", "2021-10-01", freq="QS"): v = V[q - pd.Timedelta("90D"):q - pd.Timedelta("1D")].sum(); O[str(q.date())] = list(v[(first <= q - pd.Timedelta("90D")) & (V.loc[q - pd.Timedelta("1D")] > 0)].sort_values(ascending=False).index)[:25]
    return O, L
def memb(P, L):
    m = pd.DataFrame(False, P.index, P.columns)
    for q, v in L.items(): m.loc[pd.Timestamp(q):pd.Timestamp(q) + pd.DateOffset(months=3) - Q15, [c for c in v if c in m]] = True
    return m & P.notna()
if __name__ == "__main__":
    f = C / "fall_hour.pkl"; sym = lambda c: {"BTC": "XBT", "1000PEPE": "PEPE"}.get(c, c)
    if sys.argv[1] == "find":
        out = {"columns": "falls, mean %, error, up"}; Pn = new15(OURS); Po = old15([c.removeprefix("1000") for c in OURS]); A, B = Falls(Po), Falls(Pn, binance(OURS)[list(Pn)]); both = lambda fn: pd.concat([fn(A, *ERA["2018-21"]), fn(B, *ERA["2022-26"])])
        def one(F, a, z, d=4, all_=False, **k): t, u, live = F.find(a=a, z=z, **k); return F.gain(t, live if all_ else u, d).mean(axis=1)
        g = both(one); out["(1) theirs again, our 25, 1 h after"] = show(g); out["(1) by year"] = by(g); out["(1) all coins alike"] = show(both(lambda F, a, z: one(F, a, z, all_=True))); ord_ = lambda F, a, z: 100 * float((F.P.shift(-96) / F.P - 1)[a:z].mean(axis=1).mean()); out["an ordinary 24 h, our 25"] = [round(ord_(A, *ERA["2018-21"]), 2), round(ord_(B, *ERA["2022-26"]), 2)]
        th = pd.read_csv(C / "curve2_falls.csv", parse_dates=["known"]); mine = g.index + Q15; near = np.array([np.abs((mine - x) / h(1)).min() for x in th.known]); out["their falls I find within an hour, of"] = [int((near <= 1).sum()), len(th), "mine", len(mine)]
        out["(2) the delay, kept 24 h"] = {n: show(both(lambda F, a, z: one(F, a, z, d))) for n, d in D8.items()}; O, L = lists(); PO = old15(sorted({c for v in O.values() for c in v})); PN = new15(sorted({c for v in L.values() for c in v})); HN = pd.DataFrame({f_.stem[:-4]: pd.read_pickle(f_) for f_ in (C / "fh2").glob("*.pkl") if f_.stem[:-4] in set(PN)}).asfreq("h")
        mo, mn = memb(PO, O), memb(PN, L); a_, b_ = Falls(PO, None, mo), Falls(PN, HN, mn); tb = lambda fn: pd.concat([fn(a_, *ERA["2018-21"]), fn(b_, *ERA["2022-26"])]); w = tb(one); out["(3) THE 25 MOST TRADED OF THE TIME, dead in"] = show(w) | {"by year": by(w), "an ordinary 24 h": [round(100 * float((F.P.shift(-96) / F.P - 1).where(F.mem)[x:y].mean(axis=1).mean()), 2) for F, (x, y) in ((a_, ERA["2018-21"]), (b_, ERA["2022-26"]))], "without the 5 best": [st(x.sort_values()[:-5]) for x in (w[:"2021"], w["2022":])]}; out["(3) the delay on them"] = {n: show(tb(lambda F, a, z: one(F, a, z, d))) for n, d in D8.items()}
        ours = set(OURS) | {"PEPE", "BCHABC"}; na, nb = Falls(PO, None, mo & ~mo.columns.isin(list(ours))), Falls(PN, HN, mn & ~mn.columns.isin(list(ours))); out["(3) none of ours"] = show(pd.concat([one(na, *ERA["2018-21"]), one(nb, *ERA["2022-26"])]))
        t = g.index; pay = pd.concat([a_.gain(t[t < "2022"], mo).mean(axis=1), b_.gain(t[t >= "2022"], mn).mean(axis=1)]); al = both(lambda F, a, z: one(F, a, z, all_=True)); out["(3) our falls, paid on all the coins of the time; our 25 less them"] = [show(pay), show(al - pay)]
        room = {}
        for lab, F1, F2 in (("our 25", A, B), ("coins of the time", a_, b_)):
            r = {}; 
            for k in [dict(share=x) for x in (.5, .6, .75, .9)] + [dict(days=x) for x in (0., .5, .75, 1.25, 1.5, 2.)] + [dict(agit=False)] + [dict(apart=x) for x in (12, 48, 72)]: r[str(k)] = show(pd.concat([one(F1, *ERA["2018-21"], **k), one(F2, *ERA["2022-26"], **k)]))
            room[lab] = r
        out["(6) room, one choice moved"] = room; u15 = {n: show(pd.concat([one(Falls(Po, usual=n), *ERA["2018-21"]), one(Falls(Pn, binance(OURS)[list(Pn)], usual=n), *ERA["2022-26"])])) for n in (15, 60)}; out["(6) a usual day of 15, 60 days"] = u15
        low = []; tn = w["2022":].index; F = PN.ffill(); _, u, _ = b_.find(a=ERA["2022-26"][0], z=ERA["2022-26"][1])
        for x in tn: c = u.columns[u.loc[x]]; p = F.loc[x + 4 * Q15:x + 100 * Q15, c]; low.append(100 * float((p / p.iloc[0]).mean(axis=1).min() - 1))
        out["(5) since 2022, coins of the time: lowest point in the 24 h, middle, 1 in 10, worst; worst day"] = [*[round(float(np.quantile(low, q)), 1) for q in (.5, .1, 0)], round(100 * float(w["2022":].min()), 1)]
        _, ub, lb = B.find(a=ERA["2022-26"][0], z=ERA["2022-26"][1]); tt = g["2022":].index; pd.to_pickle((tt, ub.reindex(tt), g, B.gain(tt, ub)), f); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out))
    if sys.argv[1] == "fetch":
        from spread_check import B as Y, book, num
        tt, ub, g, G = pd.read_pickle(f); D = C / "fh1"; D.mkdir(exist_ok=True); tm = [x for x in tt if x >= pd.Timestamp("2022-04-01")]
        def mark(a):
            c, s = a; r = get(f"https://futures.kraken.com/api/charts/v1/mark/PF_{sym(c)}USD/1m?from={s}&to={s + 59}")["candles"]; return float(r[0]["close"]) if r else np.nan
        J = [(x, c, int((x + Q15 + h(d)).timestamp())) for x in tm for c in ub.columns[ub.loc[x]] for d in (1, 25)]
        with ThreadPoolExecutor(16) as ex: M = list(ex.map(mark, [(c, s) for _, c, s in J]))
        pd.to_pickle(pd.DataFrame([(x, c, s, m) for (x, c, s), m in zip(J, M)], columns=["t", "c", "s", "m"]), C / "fall_hour_mark.pkl"); print("mark", flush=True)
        rn = random.Random(3); th = pd.read_csv(C / "curve2_falls.csv", parse_dates=["known"]); th = th[th.known >= "2022-02"]; pick = sorted(rn.sample(list(th.known), 25)); (D / "m1").mkdir(exist_ok=True)
        def m1(a):
            c, d = a; p = D / "m1" / f"{c}_{d}.pkl"
            if p.exists(): return
            try: z = rows(f"data/futures/um/daily/klines/{c}USDT/1m/{c}USDT-1m-{d}.zip", [0, 4]); pd.Series(z[4].to_numpy(), pd.to_datetime(z[0], unit="ms")).to_pickle(p)
            except RuntimeError: pass
        with ThreadPoolExecutor(24) as ex: list(ex.map(m1, [(c, f"{x - pd.Timedelta(days=k):%Y-%m-%d}") for x in pick for c in OURS for k in (0, 1)]))
        pd.to_pickle(pick, D / "pick.pkl"); print("minutes", flush=True); rn = random.Random(9); q = []
        for x in sorted(rn.sample(tm, 30)):
            ok = [c for c in ub.columns[ub.loc[x]] if num(Y[str(x.year)]).get(c.removeprefix("1000"), np.nan) > 0]
            for c in rn.sample(ok, min(2, len(ok))): q += [(x, c, w, int((x + Q15 + h(d)).timestamp() + 20) * 1000) for w, d in (("in", 1), ("out", 25))]
        def bk(a):
            x, c, w, T = a; p = D / f"{c}_{T}.json"
            if not p.exists():
                try: r = book(sym(c) if c != "BTC" else c, T)
                except RuntimeError: r = None
                p.write_text(json.dumps({str(k): v for k, v in r.items()} if r else None))
        pd.to_pickle(q, D / "q.pkl")
        with ThreadPoolExecutor(8) as ex: list(ex.map(bk, q))
        print("books")
    if sys.argv[1] == "read":
        from spread_check import B as Y, num
        from rebuild_traded import rates
        out = json.loads(Path(__file__).with_suffix(".json").read_text()); tt, ub, g, G = pd.read_pickle(f); D = C / "fh1"; M = pd.read_pickle(C / "fall_hour_mark.pkl"); M["k"] = M.groupby(["t", "c"]).cumcount(); m = M.pivot(index=["t", "c"], columns="k", values="m"); mk = (m[1] / m[0] - 1).unstack(); same = G.reindex(index=mk.index, columns=mk.columns).where(mk.notna()); out["(4) Kraken's mark a minute after each order, from 2022-04; Binance, same falls and coins"] = [st(mk.mean(axis=1)), st(same.mean(axis=1))]
        # the minute: share under the line on one-minute closes, state and usual day as above
        Pn = new15(OURS); F = Falls(Pn, binance(OURS)[list(Pn)]); r = []
        for x in pd.read_pickle(D / "pick.pkl"):
            v = {c: pd.concat([pd.read_pickle(p) for k in (1, 0) for p in [D / "m1" / f"{c}_{x - pd.Timedelta(days=k):%Y-%m-%d}.pkl"] if p.exists()]) for c in Pn if (D / "m1" / f"{c}_{x:%Y-%m-%d}.pkl").exists()}; P1 = pd.DataFrame({c: s[~s.index.duplicated()] for c, s in v.items()}).asfreq("min").ffill(limit=60); mv = P1 / P1.shift(1440) - 1; at = lambda z: z.reindex(columns=P1.columns).reindex(P1.index.floor("h"), method="ffill").set_axis(P1.index)
            ag, kn, U = (at(z) for z in (F.ag, F.known, F.U)); ok = kn.fillna(False).astype(bool) & mv.notna() & U.notna(); s = ((mv < -U) & ag.fillna(False).astype(bool) & ok).sum(axis=1) / ok.sum(axis=1).where(ok.sum(axis=1) >= 8); w = s[x - pd.Timedelta("3h"):x + pd.Timedelta("3h")]; on = w.index[(w >= 2 / 3).to_numpy()]; r.append(None if not len(on) else (on[0] + pd.Timedelta("1min") - x) / pd.Timedelta("1min"))
        z = np.array([v for v in r if v is not None], float); out["(1) the minute, 25 falls drawn: found, same minute, within 2 minutes, largest gap"] = [len(z), int((np.abs(z) < .5).sum()), int((np.abs(z) <= 2).sum()), round(float(np.abs(z).max()), 0) if len(z) else None]
        q = [(x, c, w, json.loads(p.read_text())) for x, c, w, T in pd.read_pickle(D / "q.pkl") for p in [D / f"{c}_{T}.json"] if p.exists()]; d = pd.DataFrame([dict(x=x, w=w, a=b["250"], b=b["2500"], ya=num(Y[str(x.year)])[c.removeprefix("1000")], yb=num(Y[f"{x.year}, 2,500"])[c.removeprefix("1000")]) for x, c, w, b in q if b and np.isfinite(b["250"])]); out["(5) books drawn, answered"] = [len(pd.read_pickle(D / "q.pkl")), len(d)]; ra = {}
        for n, a, y in (("250 USD", "a", "ya"), ("2,500 USD", "b", "yb")): v = {w: [round(float(k[a].mean()), 1), round(float(k[y].mean()), 1), round(float(k[a].mean() / k[y].mean()), 2)] for w, k in d[d[a].notna()].groupby("w")}; ra[n] = sum(v[w][2] for w in v); e = d.groupby("x")[[a, y]].mean(); e = e[a] - e[y]; out[f"(5) {n}: then, the year's, bps; ratio"] = v | {"difference, error by fall": [round(float(e.mean()), 1), round(float(e.std() / e.notna().sum() ** .5), 1)]}
        days = pd.date_range("2022-01-01", "2026-08-31"); fu = pd.DataFrame({c: rates(c.removeprefix("1000"), days) for c in mk}); fd = pd.DataFrame({c: fu[c].reindex(mk.index.normalize()).to_numpy() for c in mk}, mk.index).where(mk.notna())
        for n, col in (("250 USD", "{}"), ("2,500 USD", "{}, 2,500")):
            y = pd.DataFrame({c: [num(Y[col.format(x.year)])[c.removeprefix("1000")] for x in mk.index] for c in mk}, mk.index).where(mk.notna()); cost = 1e-4 * ra[n] * y; net = (mk - cost - fd).mean(axis=1); e = net[net.notna()]; out[f"NET at the mark, {n}"] = {"all": st(net), "cost in and out, %": round(100 * float(cost.mean(axis=1).mean()), 2), "by year": by(net), "without its 5 best": st(e.sort_values()[:-5]), "% a day of an account wholly in it": round(100 * float(e.sum()) / len(pd.date_range("2022-04-01", "2026-08-31")), 3), "worst": round(100 * float(e.min()), 1)}
        Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps({k: v for k, v in out.items() if k.startswith(("(4)", "(5)", "NET", "(1) the minute"))}, indent=0))
