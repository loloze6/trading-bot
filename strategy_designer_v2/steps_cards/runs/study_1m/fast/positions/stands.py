"""What the two passing ideas must stand (RUN.md, written before).   /root/venv/bin/python -W ignore positions/stands.py ours | time   -> positions/tables/stands_<which>.json, daily_<which>.csv.gz
ours: 25 research coins: against their price twin and the bot, neighbours, double cost, without the 20 best days, on Kraken's and on Binance's perpetual prices. time: the 25 perpetuals most traded at the time.
Why this can't leak: as ideas.py; the list of a day uses the 30 days before; funding is Binance's own on its prices; nothing after 2024-12-31 is on disk."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import ideas as I, universe as U; fast = I.fast; TWO = ("large_24", "crowd_24"); F0 = fast.cs.funding
def two(C, m, k=1.0, th=2.0):
    R = {"window": round(720 * k), "min_periods": round(480 * k)}; z = lambda x: (x - x.rolling(**R).mean()) / x.rolling(**R).std(); al, big, P = np.log(I.known(m["all_n"], C)), np.log(I.known(m["top_size"], C)), np.log(C); h = round(24 * k)
    f = lambda x, s: I.keep(s * np.sign(x).where(x.abs() > th, 0), h).where(C.notna(), 0); return {"large_24": f(z(big - al), 1), "crowd_24": f(z(al), -1), "price twin": f(z(P), 1)}, z(P)
def daily(w, px, late=0, cost=fast.COST, n=None):
    h, r, g, c, f, t, live = fast.run(w, px, late, cost); live = live if n is None else n.reindex(live.index).replace(0, np.nan); return (g - c - f).sum(axis=1).div(live).fillna(0).resample("D").sum()
def tt(d): return round(float(d.mean() / d.std() * len(d) ** .5), 2) if d.std() > 0 else None
def line(d): b = d.sort_values(ascending=False); return {"sharpe": fast.sh(d), "t": tt(d), "years": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}, "without its 20 best days": fast.sh(d.drop(b.index[:20])), "best day, worst day %": [round(100 * b.iloc[0], 1), round(100 * b.iloc[-1], 1)]}
def own(y, X):
    """What is left of y's days once the others' are taken out: a straight line; error by blocks of 5 days (Newey-West)."""
    d = pd.concat([y.rename("y")] + X, axis=1).dropna(); A = np.c_[np.ones(len(d)), d.iloc[:, 1:].to_numpy()]; v = d.y.to_numpy(); b = np.linalg.lstsq(A, v, rcond=None)[0]; e = v - A @ b; u = A * e[:, None]; S = u.T @ u
    for l in range(1, 6): g = u[l:].T @ u[:-l]; S += (1 - l / 6) * (g + g.T)
    B = np.linalg.inv(A.T @ A); s = np.sqrt(np.diag(B @ S @ B)); return {"left a day, %": round(100 * b[0], 4), "t": round(b[0] / s[0], 2), "part of the others": [round(x, 2) for x in b[1:]], "days": len(d)}
def study(C, m, px, n=None, mask=None):
    cut = lambda w: w.fillna(0) if mask is None else w.where(mask, 0); W, zp = two(C, m); W = {k: cut(w) for k, w in W.items()}; D = {k: daily(w, px, n=n) for k, w in W.items()}; bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0].rename("bot"); out = {}
    for k in TWO:
        o = {"as written": line(D[k]), "an hour late": fast.sh(daily(W[k], px, 1, n=n)), "double cost": fast.sh(daily(W[k], px, 0, 2 * fast.COST, n)), "link with the price twin": round(float(D[k].corr(D["price twin"])), 2), "link with the bot": round(float(D[k].corr(bot)), 2)}
        o["its own, twin and bot taken out"] = own(D[k], [D["price twin"], bot]); q = W[k].where(zp.abs() < 1, 0); o["only while the price is ordinary (z under 1)"] = line(daily(q, px, n=n)); o["share of its hours in that state"] = round(float((q != 0).sum().sum() / (W[k] != 0).sum().sum()), 2)
        o["same side as the twin, of 100 hours when both are on"] = round(100 * float(((W[k] == W["price twin"]) & (W[k] != 0)).sum().sum() / ((W[k] != 0) & (W["price twin"] != 0)).sum().sum())); out[k] = o
    out["price twin"] = line(D["price twin"]); out["the two together, link of their days"] = round(float(D[TWO[0]].corr(D[TWO[1]])), 2); out["neighbours, sharpe (late)"] = {}
    for a, (k, th) in {"a third shorter": (2 / 3, 2), "a third longer": (4 / 3, 2), "threshold 1.5": (1, 1.5), "threshold 2.5": (1, 2.5)}.items(): w, _ = two(C, m, k, th); out["neighbours, sharpe (late)"][a] = {x: [fast.sh(daily(cut(w[x]), px, n=n)), fast.sh(daily(cut(w[x]), px, 1, n=n))] for x in TWO}
    return out, pd.DataFrame(D)
def binance(x, cols): C = x["close"].reindex(columns=cols)["2021-10":]; fd = x["funding"].reindex(columns=cols).resample("D").sum(); fast.cs.funding = lambda i, c: fd.reindex(i).reindex(columns=c); return C, {"close": C, "bar": "1h", "from": fast.FIRST}
if __name__ == "__main__":
    x = U.load(); out, S = {}, {}
    if sys.argv[1] == "ours":
        C = fast.panel("1h", late=True)["close"]["2021-06":]; m = I.metrics(C.columns); out["Kraken"], S["Kraken"] = study(C, m, {"close": C, "bar": "1h", "from": fast.FIRST})
        nm = {I.NAME(c): c for c in C.columns}; mb = {k: v.rename(columns={c: p for p, c in nm.items()}) for k, v in m.items()}; B, px = binance(x, list(nm)); out["Binance perpetuals"], S["Binance"] = study(B, mb, px)
    else:
        M = U.member(x); cols = list(M.columns[M.any()]); m = I.metrics(cols, lambda p: p); miss = sorted(set(cols) - set(m["oi"])); assert not miss, miss; C, px = binance(x, cols); mask = M.reindex(columns=cols).reindex(C.index.normalize()).set_axis(C.index).fillna(False).astype(bool); n = mask.sum(axis=1)
        out["members a day"] = {int(y): round(float(v.mean()), 1) for y, v in n["2022":].groupby(n["2022":].index.year)}; ours = {I.NAME(c) for c in fast.COINS}; out["of them ours, of 100"] = round(100 * float(mask[[c for c in cols if c in ours]]["2022":].sum().sum() / mask["2022":].sum().sum()))
        out["at the time"], S["time"] = study(C, m, px, n, mask); o = mask.loc[:, [c not in ours for c in cols]]; keep = list(o.columns); out["those not ours"], _ = study(C[keep], {k: v[[c for c in keep if c in v]] for k, v in m.items()}, px | {"close": C[keep]}, o.sum(axis=1), o)
    (HERE / f"tables/stands_{sys.argv[1]}.json").write_text(json.dumps(out, indent=1) + "\n"); pd.concat(S, axis=1).to_csv(HERE / f"daily_{sys.argv[1]}.csv.gz", float_format="%.6g"); print(json.dumps(out, indent=1))
