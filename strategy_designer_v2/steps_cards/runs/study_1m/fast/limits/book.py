"""From orders to a result: runs an order rule on every coin and gives the brief's measures. Used by every strategy script of direction 5.
  import book; book.result(rule, "name", args)      rule(a, *args) -> sim.orders(...) decided at closed bars of the coin a (sim.load); it must be a module-level function
- Coins: fast.py's 25 research coins with Binance spot minutes to 2021 (18 have some), each after its first 90 days. Known bias: these coins still trade in 2026; coins that died are missing: it flatters buying falls.
- Readings of one rule, NOT variants: as decided | one bar late (the same orders at the same prices, sent `bar` minutes later) | filled only 2 bps beyond | market at 5 bps + half the coin's spread of 2026-12.
- "missed, would have made": entered at the price of the decision, out when due, before costs. "all, if every order were filled there": the ceiling, not a result.
- One line per result in results.jsonl (every variant run stays there: the count), the daily series in daily/<name>.csv.gz."""
import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, sim
from sim import HERE
import fast, cross_section as cs
sys.path.insert(0, str(HERE.parents[1]))
FOLDER = os.environ.get("MINUTES", "choose"); COINS = [c for c in fast.COINS if (sim.CACHE / FOLDER / f"{c}.npz").exists()]; bps = lambda x: round(1e4 * float(x), 1)
def spread():
    d = pd.DataFrame([json.loads(l) for l in (HERE.parents[1] / "depth.jsonl").open()]); d = d[d.bps.notna()] if "bps" in d else d; return d.assign(h=d.bps.str[0].astype(float)).groupby("coin").h.median() / 1e4
def one(j):
    c, rule, args, bar, readings = j; a = sim.load(c, FOLDER); born = a["first"] + 90 * 1440; O = rule(a, *args); O = O[O.i >= born].reset_index(drop=True); D = len(a["c"]) // 1440 + 1; ix = pd.to_datetime(a["t0"] * 60, unit="s") + pd.to_timedelta(np.arange(D), unit="D")
    F = cs.funding(ix, [c])[c]; h = float(spread().get(c, 5e-4)); out = {}; live = pd.Series((np.arange(D) * 1440 >= born) * 1.0, index=ix)
    for r in readings:
        k = sim.walk(a, O.assign(i=O.i + bar, x=O.x + bar)[lambda q: q.i < len(a["c"]) - 1] if r == "late" else O, 2e-4 if r == "2 bps beyond" else 0.0); out[r] = sim.days(a, k, F, 5e-4 + h if r == "5 bps + spread" else sim.MARKET)
        if r == "as decided": T = k.assign(coin=c, day=ix[np.minimum(k.i // 1440, D - 1)], first=np.where(k.em >= 0, k.side * (a["c"][np.maximum(k.em, 0)] / k.ep - 1), 0))
    return c, out, T, live
def daily(P, L, col=None):
    x = {c: (v[col] if col else v.gross - v.fee - v.fund) for c, v in P.items()}; return pd.DataFrame(x).fillna(0).sum(axis=1).div(L.sum(axis=1).replace(0, np.nan)).dropna()
def st(d): d = d[(d != 0).idxmax():]; return {"sharpe": fast.sh(d), "t": round(float(d.mean() / d.std() * len(d) ** .5), 2) if d.std() > 0 else None}
def result(rule, name, args=(), bar=60, readings=("as decided", "late", "2 bps beyond", "5 bps + spread"), save=True, verbose=True):
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, [(c, rule, args, bar, readings) for c in COINS]))
    L = pd.DataFrame({c: l for c, _, _, l in R}).fillna(0); T = pd.concat([t for _, _, t, _ in R], ignore_index=True); P = {r: {c: o[r] for c, o, _, _ in R} for r in readings}; k = T[T.em >= 0]; w = k["size"]; W = w.sum()
    d = daily(P["as decided"], L); d = d[(d != 0).idxmax():] if (d != 0).any() else d; e = (1 + d).cumprod(); g = daily(P["as decided"], L, "gross")[d.index]; M = T[T.em < 0]; av = lambda x, q: float((x * q).sum() / q.sum()) if q.sum() else 0.0
    o = {"name": name, "minutes": FOLDER, "days": len(d), "from": str(d.index[0].date()), "to": str(d.index[-1].date())} | st(d) | {"sharpe before costs": fast.sh(g), "a day, % of the account": round(100 * float(d.mean()), 4), "worst fall %": round(100 * float(1 - (e / e.cummax()).min()), 1),
         "sharpe by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year) if len(v) > 30}, "orders filled %": round(100 * len(k) / len(T), 1), "filled, trades a day": round(len(k) / len(d), 1), "right, of 100": round(100 * float((k.g > 0).mean()), 1),
         "right on the 20 % largest": round(100 * float((k.g > 0)[k.g.abs() >= k.g.abs().quantile(.8)].mean()), 1), "gain a filled trade, bps": bps(av(k.g, w)), "its error": bps(((k.g - av(k.g, w)) * w).groupby(k.day).sum().pow(2).sum() ** .5 / W), "inside the minute of the fill": bps(av(k["first"], w)), "costs": bps(av(k.fee, w)), "after costs": bps(av(k.g - k.fee, w)),
         "the filled, from the decision's price": bps(av(k.paper, w)), "missed, would have made": bps(av(M.paper, M["size"])), "all, if every order were filled there": bps(av(T.paper, T["size"])), "exits %: target, protection, due limit, due market": [round(100 * float((k.why == q).mean()), 1) for q in (1, 2, 3, 4)], "entries at market %": round(100 * float((k.ek == 0).mean()), 1),
         "money at work %": round(100 * float(daily(P["as decided"], L, "work").mean()), 1), "purchases, sales: after costs": [bps(av((k.g - k.fee)[m], w[m])) for m in (k.side > 0, k.side < 0)]}
    for r in readings[1:]: o[r] = st(daily(P[r], L))
    bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; z = pd.concat({"bot": bot, "x": d}, axis=1).dropna()
    if len(z) > 200: u = (z / z.rolling(90, min_periods=60).std().shift(1).replace(0, np.nan)).dropna(); o["beside the bot"] = {"correlation, 7 days": round(float(z.resample("7D").sum().corr().iloc[0, 1]), 2), "bot": fast.sh(u.bot), "with a quarter of the risk in it": fast.sh(.75 * u.bot + .25 * u.x), "days": len(u)}
    if save:
        with (HERE / "results.jsonl").open("a") as f: f.write(json.dumps(o) + "\n")
        (HERE / "daily").mkdir(exist_ok=True); d.rename("x").to_csv(HERE / f"daily/{name}.csv.gz", float_format="%.6g")
    if verbose: print(json.dumps(o), flush=True)
    return o, T, d
def swing(c): return pd.Series(np.log(c)).diff().rolling(720, min_periods=600).std().to_numpy()      # a coin's usual hourly move, 30 days, closed hours only
def table(R, cols): print(pd.DataFrame([{"name": o["name"]} | {k: (o[k]["sharpe"] if isinstance(o[k], dict) and "sharpe" in o[k] else o[k]) for k in cols} for o in R]).to_string(index=False))
