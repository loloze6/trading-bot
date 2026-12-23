"""From orders to a result: runs an order rule on every coin and gives the brief's measures. Used by every strategy script of direction 5.
  import book; book.result(rule, "name", args)      rule(a, *args) -> sim.orders(...) decided at closed bars of the coin a (sim.load); it must be a module-level function
- Coins: fast.py's 25 research coins with Binance spot minutes to 2021 (18 have some), each after its first 90 days. Known bias: these coins still trade in 2026; coins that died are missing: it flatters buying falls.
- Readings of one rule, NOT variants: as decided | one bar late (the same orders at the same prices, sent `bar` minutes later) | filled only 2 bps, or 20 bps beyond | market at 5 bps + half the coin's spread of 2026-12.
- THE BAR MUST BE PASSED ON "20 BPS BEYOND" TOO (2026-12-24, fills_check.py): in 2022 Kraken Futures filled 96 % of the orders Binance went 20 bps beyond, 29 % of those it went 0 to 2 bps beyond.
- "as Kraken filled": each order needs the market to go beyond it by an amount drawn from Kraken's fills of 2022 (sim.drawn). For information, between the two; it passes no bar.
- "without the market": what is left of the days once the part explained by all the coins' average move is taken out (one line fitted on the days shown): a purchase that waits also earns from a rising market.
- "missed, would have made": entered at the price of the decision, out when due, before costs. "all, if every order were filled there": the ceiling, not a result.
- One line per result in results.jsonl (every variant run stays there: the count), the daily series in daily/<name>.csv.gz."""
import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, sim
from sim import HERE
import fast, cross_section as cs
sys.path.insert(0, str(HERE.parents[1]))
FOLDER = os.environ.get("MINUTES", "choose"); COINS = [c for c in fast.COINS if (sim.CACHE / FOLDER / f"{c}.npz").exists()] if FOLDER != "others" else sorted(f.stem for f in (sim.CACHE / FOLDER).glob("*.npz")); bps = lambda x: round(1e4 * float(x), 1)
def spread():
    d = pd.DataFrame([json.loads(l) for l in (HERE.parents[1] / "depth.jsonl").open()]); d = d[d.bps.notna()] if "bps" in d else d; return d.assign(h=d.bps.str[0].astype(float)).groupby("coin").h.median() / 1e4
LOAD, FROM, MEMBERS = sim.load, None, None      # MEMBERS (at_the_time.py): days x coins, True where the coin may be ordered that day; the money is then shared among them
#     # final.py sets them: the days counted start at FROM, the earlier ones only warm the signal up
def one(j):
    c, rule, args, bar, readings = j; a = LOAD(c, FOLDER); born = a["first"] + 90 * 1440; O = rule(a, *args); O = O[O.i >= born].reset_index(drop=True); D = len(a["c"]) // 1440 + 1; ix = pd.to_datetime(a["t0"] * 60, unit="s") + pd.to_timedelta(np.arange(D), unit="D")
    if MEMBERS is not None: mem = MEMBERS[c].reindex(ix).fillna(False).to_numpy(bool); O = O[mem[O.i.to_numpy() // 1440]].reset_index(drop=True)
    F = cs.funding(ix, [c])[c]; h = float(spread().get(c, 5e-4)); out = {}; live = pd.Series((np.arange(D) * 1440 >= born) * 1.0, index=ix)
    if MEMBERS is not None: live = pd.Series(mem * 1.0, index=ix)
    for r in readings:
        k = sim.walk(a, O.assign(i=O.i + bar, x=O.x + bar)[lambda q: q.i < len(a["c"]) - 1] if "late" in r else O, 2e-4 if r == "2 bps beyond" else 20e-4 if "20" in r else "kraken" if "Kraken" in r else 0.0); out[r] = sim.days(a, k, F, 5e-4 + h if r == "5 bps + spread" else 2 * sim.MARKET if r == "20 bps beyond, double cost" else sim.MARKET, 2 * sim.MAKER if "double" in r else sim.MAKER)
        if r == "as decided": T = k.assign(coin=c, day=ix[np.minimum(k.i // 1440, D - 1)], first=np.where(k.em >= 0, k.side * (a["c"][np.maximum(k.em, 0)] / k.ep - 1), 0))
    m = pd.Series(a['c'][np.minimum(np.arange(D) * 1440 + 1439, len(a['c']) - 1)], index=ix).pct_change(); return c, out, T, live, m
def daily(P, L, col=None):
    x = {c: (v[col] if col else v.gross - v.fee - v.fund) for c, v in P.items()}; d = pd.DataFrame(x).fillna(0).sum(axis=1).div(L.sum(axis=1).replace(0, np.nan)).dropna(); return d[FROM:] if FROM else d
def st(d): d = d[(d != 0).idxmax():]; return {"sharpe": fast.sh(d), "t": round(float(d.mean() / d.std() * len(d) ** .5), 2) if d.std() > 0 else None}
def alone(d, m):
    d = d[(d != 0).idxmax():]; z = pd.concat([d, m], axis=1).dropna(); y, x = z.iloc[:, 0], z.iloc[:, 1]; b = y.cov(x) / x.var(); e = y - b * x; return {"share of the market held": round(float(b), 3), "sharpe": fast.sh(e), "t": round(float(e.mean() / e.std() * len(e) ** .5), 2)}
def result(rule, name, args=(), bar=60, readings=("as decided", "20 bps beyond", "as Kraken filled", "late", "20 bps beyond, late", "20 bps beyond, double cost", "2 bps beyond", "5 bps + spread"), save=True, verbose=True):
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, [(c, rule, args, bar, readings) for c in COINS]))
    L = pd.DataFrame({c: l for c, _, _, l, _ in R}).fillna(0); mk = (pd.DataFrame({c: m for c, _, _, _, m in R}).fillna(0) * L).sum(axis=1) / L.sum(axis=1).replace(0, np.nan); T = pd.concat([t for _, _, t, _, _ in R], ignore_index=True); P = {r: {c: o[r] for c, o, _, _, _ in R} for r in readings}; k = T[T.em >= 0]; w = k["size"]; W = w.sum()
    d = daily(P["as decided"], L); d = d[(d != 0).idxmax():] if (d != 0).any() else d; e = (1 + d).cumprod(); g = daily(P["as decided"], L, "gross")[d.index]; M = T[T.em < 0]; av = lambda x, q: float((x * q).sum() / q.sum()) if q.sum() else 0.0
    o = {"name": name, "minutes": FOLDER, "days": len(d), "from": str(d.index[0].date()), "to": str(d.index[-1].date())} | st(d) | {"sharpe before costs": fast.sh(g), "a day, % of the account": round(100 * float(d.mean()), 4), "worst fall %": round(100 * float(1 - (e / e.cummax()).min()), 1),
         "sharpe by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year) if len(v) > 30}, "orders filled %": round(100 * len(k) / len(T), 1), "filled, trades a day": round(len(k) / len(d), 1), "right, of 100": round(100 * float((k.g > 0).mean()), 1),
         "right on the 20 % largest": round(100 * float((k.g > 0)[k.g.abs() >= k.g.abs().quantile(.8)].mean()), 1), "gain a filled trade, bps": bps(av(k.g, w)), "its error": bps(((k.g - av(k.g, w)) * w).groupby(k.day).sum().pow(2).sum() ** .5 / W), "inside the minute of the fill": bps(av(k["first"], w)), "costs": bps(av(k.fee, w)), "after costs": bps(av(k.g - k.fee, w)),
         "the filled, from the decision's price": bps(av(k.paper, w)), "missed, would have made": bps(av(M.paper, M["size"])), "all, if every order were filled there": bps(av(T.paper, T["size"])), "exits %: target, protection, due limit, due market": [round(100 * float((k.why == q).mean()), 1) for q in (1, 2, 3, 4)], "entries at market %": round(100 * float((k.ek == 0).mean()), 1),
         "money at work %": round(100 * float(daily(P["as decided"], L, "work").mean()), 1), "purchases, sales: after costs": [bps(av((k.g - k.fee)[m], w[m])) for m in (k.side > 0, k.side < 0)]}
    o["without the market"] = alone(d, mk)
    for r in readings[1:]:
        x = daily(P[r], L); o[r] = st(x)
        if r == "20 bps beyond": o[r] |= {"without its 10 best days": st(x.drop(x.nlargest(10).index))["t"], "by year": {int(y): fast.sh(v) for y, v in x.groupby(x.index.year) if len(v) > 30}, "without the market": alone(x, mk)["t"], "a day, %": round(100 * float(x.mean()), 4)}
    bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; z = pd.concat({"bot": bot, "x": d}, axis=1).dropna()
    if len(z) > 200: u = (z / z.rolling(90, min_periods=60).std().shift(1).replace(0, np.nan)).dropna(); o["beside the bot"] = {"correlation, 7 days": round(float(z.resample("7D").sum().corr().iloc[0, 1]), 2), "bot": fast.sh(u.bot), "with a quarter of the risk in it": fast.sh(.75 * u.bot + .25 * u.x), "days": len(u)}
    o["distance to 2 % a day"] = fast.distance(d); 
    if "20 bps beyond" in P: o["20 bps beyond"]["distance to 2 % a day"] = fast.distance(daily(P["20 bps beyond"], L))
    if save:
        f = HERE / "results.jsonl"; had = [q for q in (json.loads(q) for q in f.read_text().splitlines()) if (q["name"], q["minutes"]) != (name, FOLDER)] if f.exists() else []; f.write_text("".join(json.dumps(q) + "\n" for q in had + [o]))
        (HERE / "daily").mkdir(exist_ok=True); d.rename("x").to_csv(HERE / f"daily/{name}{'' if FOLDER == 'choose' else ' ' + FOLDER}.csv.gz", float_format="%.6g")
    if verbose: print(json.dumps(o), flush=True)
    return o, T, d
def swing(c): return pd.Series(np.log(c)).diff().rolling(720, min_periods=600).std().to_numpy()      # a coin's usual hourly move, 30 days, closed hours only
def table(R):
    """t of each reading, the years on both fills, and the trade's account."""
    f = lambda y: " ".join(str(y.get(k, "-")) for k in (2018, 2019, 2020, 2021))
    print(pd.DataFrame([{"name": o["name"], "sharpe": o["sharpe"], "t": o["t"], "t late": o["late"]["t"], "t 20bps": o["20 bps beyond"]["t"], "t Kraken": o["as Kraken filled"]["t"], "t 20bps late": o["20 bps beyond, late"]["t"], "t 20bps x2 cost": o["20 bps beyond, double cost"]["t"], "t 20bps no 10 best": o["20 bps beyond"]["without its 10 best days"], "t no market": o["without the market"]["t"], "t 20bps no market": o["20 bps beyond"]["without the market"], "years 18-21": f(o["sharpe by year"]), "20bps": f(o["20 bps beyond"]["by year"]), "filled %": o["orders filled %"], "a day": o["filled, trades a day"], "gain": o["gain a filled trade, bps"], "cost": o["costs"], "buys sells after": o["purchases, sales: after costs"], "missed": o["missed, would have made"], "right": o["right, of 100"], "with bot": o.get("beside the bot", {}).get("with a quarter of the risk in it")} for o in R]).to_string(index=False), flush=True)
