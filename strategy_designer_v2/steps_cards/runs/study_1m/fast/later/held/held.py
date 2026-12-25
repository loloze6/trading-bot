"""Bitcoin held, the others sold: the 8 versions and the judges of RUN.md (rules written before).   VENV_PYTHON -W ignore later/held/held.py test | run   -> later/held/tables/held.json, daily.csv.gz
Why this can't leak: at each renewal the list, the swings and the sizes use closes and money up to that close; stops act at a close on that close; funding is the day's own; nothing after 2026-08-31 is on disk."""
import json, sys, urllib.request
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; FAST = HERE.parents[1]; D = Path("/root/later"); D1 = pd.Timedelta("1D"); END = pd.Timestamp("2026-08-31")
NOT = {"BTCDOM", "DEFI", "BLUEBIRD", "FOOTBALL", "USDC", "BZ", "CL", "CRCL", "EWY", "INTC", "MSTR", "NVDA", "TSLA", "XAG", "XAU", "PAXG", "XAUT", "EUR", "GBP", "AUD"}; base = lambda p: p[:-4].removeprefix("1000000").removeprefix("1000")
VER = {"1": dict(), "2": dict(step="QS"), "3": dict(risk=True), "4": dict(third=True), "5": dict(stop=1.5), "6": dict(trim=1.5), "7": dict(held="ETHUSDT"), "8": dict(third=True, stop=1.5)}
NAME = {"1": "1 BTC / the 59, month", "2": "2 quarter", "3": "3 equal risk", "4": "4 most restless third", "5": "5 closed after +50 %", "6": "6 cut back at 1.5 times", "7": "7 ETH held", "8": "8 = 4 + 5"}
sys.path.insert(0, str(HERE.parent)); import exchanges as EX      # coins exchanged for another number of coins, names given to another coin (2026-12-25)
def tables():
    j = lambda n: {k: pd.concat([a[k], b[k]]).sort_index() for a, b in ((EX.read(n, D / "before"), EX.read(n, D)),) for k in ("close", "value")}; P, S = j("perp"), j("spot"); F = pd.concat([EX.read("funding", D / "before"), EX.read("funding", D)]).sort_index(); out = []
    for x in (P, S):
        k = [p for p in x["close"] if base(p) not in NOT]; c, v = (x[n][k][~x[n].index.duplicated()].asfreq("D") for n in ("close", "value")); assert c.index.max() <= END; out += [c, v]
    return (*out, F[~F.index.duplicated()].asfreq("D"))
def yearly(d): return 1.6 if d.year <= 2022 else 1.4 if d.year == 2023 else 1.
def rate(p, k, d): return 1e-4 * yearly(d) * (5.2 if p == "BTCUSDT" else 5.5 if p == "ETHUSDT" else 9.5 if k < 12 else 15 if k < 60 else 25)
def book(C, V, F, a, z, lo=0, hi=60, least=15, step="MS", risk=False, third=False, stop=None, trim=None, held="BTCUSDT", late=0, cost=1., allowed=None):
    """Day by day: net, and its parts (moves, funding, cost, traded), in shares of the account at the day's start; and one row a coin and period."""
    born = C.apply(pd.Series.first_valid_index); r = C.pct_change(fill_method=None); full = C.ffill(); starts = [s for s in pd.date_range(a, z, freq=step)]; pos, days, coins, rt = {}, [], [], {}
    for i, s in enumerate(starts):
        d = s - D1; fill = d + late * D1; e = min((starts[i + 1] - D1 if i + 1 < len(starts) else pd.Timestamp(z)) + (late * D1 if i + 1 < len(starts) else 0 * D1), C.index[-1]); v = V[d - 89 * D1:d].sum(); ok = [p for p in C if pd.notna(born[p]) and born[p] <= d - 89 * D1 and pd.notna(C.at[d, p])]; rank = v[ok].sort_values(ascending=False).index; no = {p: k for k, p in enumerate(rank)}; L = [p for p in rank[lo:hi] if p != "BTCUSDT" and p != held and (allowed is None or allowed(p, s))]
        if third: L = list(r.loc[d - 89 * D1:d, L].std().nlargest(len(L) // 3).index)
        if len(L) < least or held not in no: tgt = {}
        else:
            h = 1.
            if risk: q = r.loc[d - 89 * D1:d]; h = min(2., float(q[L].mean(axis=1).std() / q[held].std()))
            tgt = {held: h} | {p: -1. / len(L) for p in L}
        rt |= {p: rate(p, no[p], s) for p in tgt}; tr = {p: abs(tgt.get(p, 0) - pos.get(p, 0)) for p in set(tgt) | set(pos)}; first = [sum(tr.values()), cost * sum(x * rt[p] for p, x in tr.items())]
        if not tgt: pos = {}; days += [(t, 0., 0., first[1] if t == fill + D1 else 0., first[0] if t == fill + D1 else 0., 0) for t in pd.date_range(fill + D1, e)]; continue
        ps = list(tgt); w0 = np.array([tgt[p] for p in ps]); w = w0.copy(); T = pd.date_range(fill + D1, e); X = full.loc[fill:e, ps].to_numpy(float); X = X / X[0]; f = F.reindex(columns=ps).reindex(T).to_numpy(float) if F is not None else np.where(np.array(ps) == held, .000237, 0.) * np.ones((len(T), 1)); f = np.nan_to_num(f); R = np.array([rt[p] for p in ps]); E = 1.; pn = np.zeros(len(ps)); traded_c = 0.
        for k, t in enumerate(T, 1):
            mv = w * (X[k] - X[k - 1]); fu = -w * X[k - 1] * f[k - 1]; x = first[0] if k == 1 else 0.; c = first[1] if k == 1 else 0.; pn += mv + fu
            if stop: g = (w < 0) & (X[k] >= stop); x += float(np.abs(w * X[k])[g].sum()); c += cost * float((np.abs(w * X[k]) * R)[g].sum()); w = np.where(g, 0., w)
            if trim: g = (w < 0) & (w * X[k] <= trim * w0 - 1e-12) & (w0 < 0); n = np.where(g, w0 / X[k], w); x += float((np.abs(n - w) * X[k]).sum()); c += cost * float((np.abs(n - w) * X[k] * R).sum()); w = n
            days.append((t, mv.sum() / E, fu.sum() / E, c / E, x / E, len(ps) - 1)); E += mv.sum() + fu.sum() - c
        pos = {p: float(w[m] * X[-1, m] / E) for m, p in enumerate(ps) if w[m]}; coins += [(s, p, w0[m], X[-1, m] - 1, X[:, m].max() - 1, pn[m]) for m, p in enumerate(ps)]
    d = pd.DataFrame(days, columns=["day", "moves", "funding", "cost", "traded", "coins"]).set_index("day"); d["net"] = d.moves + d.funding - d.cost; return d[a:z], pd.DataFrame(coins, columns=["s", "coin", "size", "gain", "top", "pnl"])
def sharpe(x): return float(x.mean() / x.std() * 365 ** .5) if x.std() > 0 else float("nan")
def error(x, n=2000): v = x.to_numpy(); m = len(v); g = np.random.default_rng(0); k = m // 30 + 1; ix = (g.integers(0, max(m - 30, 1), (n, k))[:, :, None] + np.arange(30)).reshape(n, -1)[:, :m]; y = v[ix]; return float((y.mean(1) / y.std(1) * 365 ** .5).std())
def fall(x): e = (1 + x).cumprod(); return float(1 - (e / e.cummax().clip(lower=1)).min())
bot = pd.read_csv(FAST / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]
def line(d, c, held="BTCUSDT"):
    dead = d.index[(1 + d.net).cumprod() <= 0]      # an account that lost everything is over: only its last day and what was before are told
    if len(dead): b = d.net[:dead[0]]; q = c[(c.coin != held) & (c.s <= dead[0])]; return {"ACCOUNT LOST ON": str(dead[0].date()), "from": str(d.index[d.coins > 0][0].date()), "each year before, %": {int(y): round(100 * float((1 + v).prod() - 1), 1) for y, v in b[:-1].groupby(b[:-1].index.year)}, "sharpe to the day before the last month": round(sharpe(b[:dead[0] - pd.DateOffset(months=1)][d.coins > 0]), 2), "worst five": [f"{base(p)} {str(s)[:7]} {100 * v:.1f}" for s, p, v in q.nsmallest(5, "pnl")[["s", "coin", "pnl"]].itertuples(index=False)]}
    x = d.net[d.coins > 0]; k = d.loc[x.index]; mo = x.resample("MS").sum() * 100; sold = c[c.coin != held]; av = sold.groupby(sold.s.dt.to_period("M").dt.start_time).gain.mean(); kind = pd.Series(np.where(av < -.05, "falls", np.where(av > .05, "rises", "flat")), av.index); mk = kind.reindex(mo.index).dropna(); pn = sold.pnl.sum(); two = sold[sold.top >= 1]
    o = {"from": str(x.index[0].date()), "sharpe": round(sharpe(x), 2), "error": round(error(x), 2), "t": round(sharpe(x) * (len(x) / 365) ** .5, 2), "% a year, simple": round(36500 * x.mean(), 1), "swing % a year": round(100 * x.std() * 365 ** .5, 1), "worst fall %": round(100 * fall(x), 1), "each year, %": {int(y): round(100 * float((1 + v).prod() - 1), 1) for y, v in x.groupby(x.index.year)}, "sharpe by year": {int(y): round(sharpe(v), 2) for y, v in x.groupby(x.index.year)},
         "points a year: moves, funding, cost": [round(36500 * k[n].mean() * s, 1) for n, s in (("moves", 1), ("funding", 1), ("cost", -1))], "traded a day / account": round(float(k.traded.mean()), 4), "net gain a dollar traded, bps": round(1e4 * float(k.net.sum() / k.traded.sum()), 1), "coins sold, middle": int(k.coins.median()), "worst day %": round(100 * float(x.min()), 1), "worst month %": round(float(mo.min()), 1)}
    if len(mk) == len(mo): o["months by the average sold coin: mean % (error), n"] = {n: f"{mo[mk == n].mean():.1f} ({mo[mk == n].std() / (mk == n).sum() ** .5:.1f}), {(mk == n).sum()}, above 0 {(mo[mk == n] > 0).sum()}" for n in ("falls", "flat", "rises")}
    yrs = len(x) / 365; o["coins that at least doubled inside a period"] = {"cases": len(two), "of": len(sold), "cost, points a year": round(100 * float(two.pnl.sum()) / yrs, 1), "all other sold coins, points a year": round(100 * float(pn - two.pnl.sum()) / yrs, 1), "worst five": [f"{base(p)} {str(s)[:7]} {100 * v:.1f}" for s, p, v in sold.nsmallest(5, "pnl")[["s", "coin", "pnl"]].itertuples(index=False)]}
    b = pd.concat({"bot": bot, "x": x}, axis=1).dropna()
    if len(b) > 200: v = b.rolling(90, min_periods=60).std().shift(1); u = (b / v).dropna(); w = b.resample("7D").sum(); o["beside the bot"] = {"link, 7 days": round(float(w.corr().iloc[0, 1]), 2), "bot": round(sharpe(u.bot), 2), "with a quarter of the risk": round(sharpe(.75 * u.bot + .25 * u.x), 2)}
    return o
def test():
    ix = pd.date_range("2020-01-01", "2020-08-31"); C = pd.DataFrame(100., ix, ["BTCUSDT", "AUSDT", "BUSDT"]); V = C * 0 + [3., 2., 1.]; F = C * 0; k = dict(least=2, hi=60, cost=0.)
    C.loc["2020-06-10":, "BTCUSDT"] = 110; C.loc["2020-06-15":, "AUSDT"] = 200; d, c = book(C, V, F, "2020-06-01", "2020-07-31", **k); assert abs((1 + d.net).prod() - (1 + .1 - .5)) < 1e-12, (1 + d.net).prod(); assert abs(c.pnl.sum() + .4) < 1e-12
    d, _ = book(C, V, F, "2020-06-01", "2020-07-31", stop=1.5, **k); assert abs((1 + d.net).prod() - .6) < 1e-12; C.loc["2020-06-20":, "AUSDT"] = 300; d, _ = book(C, V, F, "2020-06-01", "2020-06-30", stop=1.5, **k); assert abs((1 + d.net).prod() - .6) < 1e-12
    d, _ = book(C, V, F, "2020-06-01", "2020-06-30", trim=1.5, **k); assert abs((1 + d.net).prod() - (1.1 - .5 - .25)) < 1e-12; d, _ = book(C * 0 + 100, V, F + .001, "2020-06-01", "2020-06-30", **k); assert abs(d.funding.sum()) < 1e-12
    G = F.copy(); G["AUSDT"] = .001; d, _ = book(C * 0 + 100, V, G, "2020-06-01", "2020-06-30", **k); assert abs((1 + d.net).prod() - (1 + 30 * .5 * .001)) < 1e-9; d, _ = book(C * 0 + 100, V, F, "2020-06-01", "2020-06-30", least=2); assert abs(d.traded.sum() - 2) < 1e-9 and abs(d.cost.sum() - (5.2 + 9.5) * 1.6e-4) < 1e-9
    C = C * 0 + 100; C.loc["2020-06-15":, "BUSDT"] = np.nan; C.loc["2020-06-14", "BUSDT"] = 10; d, c = book(C, V, F, "2020-06-01", "2020-07-31", **k); assert abs((1 + d.net).prod() - 1.45) < 1e-9, (1 + d.net).prod(); print("tests: a doubling, a stop, a cut back, funding on each side, cost of entering, a dead coin: ok")
if __name__ == "__main__":
    test()
    if sys.argv[1] == "run":
        PC, PV, SC, SV, F = tables(); j = PC["2021-10":].pct_change(fill_method=None).stack(); print("daily moves over 300 %, 2021-10 on:", [(str(t.date()), p, round(v, 1)) for (t, p), v in j[j > 3].items()]); out, S = {}, {}; A, Z = "2022-01-01", "2026-08-31"; ap = lambda n, x: (out.__setitem__(n, x), print(n, "|", json.dumps(x), flush=True))
        for k, v in VER.items(): d, c = book(PC, PV, F, A, Z, **v); S[NAME[k]] = d.net; ap(NAME[k], line(d, c, v.get("held", "BTCUSDT")))
        for k, v in VER.items():
            m = v | {"held": v.get("held", "BTCUSDT")}
            for n, kw in {"one day late": dict(late=1), "double cost": dict(cost=2.)}.items(): d, c = book(PC, PV, F, A, Z, **v, **kw); out.setdefault(n, {})[NAME[k]] = round(sharpe(d.net), 2) if ((1 + d.net).cumprod() > 0).all() else "lost"
            d, c = book(PC, PV, F, A, Z, lo=100, hi=160, **v); S["J1 " + NAME[k]] = d.net; ap("J1, places 101 to 160: " + NAME[k], line(d, c, m["held"]))
            d, c = book(SC, SV, None, "2018-01-01", "2021-12-31", least=8 if not v.get("third") else 3, **v); S["J2 " + NAME[k]] = d.net; ap("J2, 2018 to 2021, spot: " + NAME[k], line(d, c, m["held"]))
        print("one day late", out["one day late"], "\ndouble cost", out["double cost"])
        I = json.load(urllib.request.urlopen(urllib.request.Request("https://futures.kraken.com/derivatives/api/v3/instruments", headers={"User-Agent": "research-client"}), timeout=60))["instruments"]; K = {i["base"]: i["openingDate"][:10] for i in I if i["symbol"].startswith("PF_") and i["symbol"].endswith("USD")}
        for k in ("1", "4"): d, c = book(PC, PV, F, "2022-04-01", Z, allowed=lambda p, s: K.get(base(p), "9") <= str(s.date()), least=8, **VER[k]); ap("K, contract open on Kraken: " + NAME[k], line(d, c))
        (HERE / "tables/held.json").write_text(json.dumps(out, indent=1) + "\n"); pd.DataFrame(S).to_csv(HERE / "tables/daily.csv.gz", float_format="%.6g")
