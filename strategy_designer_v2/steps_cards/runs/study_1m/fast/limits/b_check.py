"""Trying to break the one variant of strategy B that passes its bar (`k 4 H4`), its neighbour `k 3 H4` beside. No choice is made here; nothing is a variant.
  STUDY_CACHE=DIR [MINUTES=choose_perp] VENV_PYTHON runs/study_1m/fast/limits/b_check.py [C]      C: the same questions, unchanged, for strategy C's `k4 half` and its market version `D k4 half` (c_check.json)
Asked, written before the result (each on both fills): it is a bet, not an accident, if after costs (1) it still earns without its 10 best days; (2) it earns on at least two coins in three;
(3) BTC and ETH, where Binance's fills and Kraken's agree 90 % of the time, earn too; (4) it earns with orders live one minute later (lag 2) and with market exits at twice the cost (19 bps).
Shown: the hours of fills (how many separate events), the worst days, how much falls after the fill.
Why this can't leak: the same orders as b_levels.py."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, sim, book, b_levels, c_falls, d_market, fast
RULE = {'B': b_levels.rule, 'C': c_falls.rule, 'D': d_market.rule}
def one(j):
    c, (w, v) = j; a = sim.load(c, book.FOLDER); O = RULE[w](a, *v); born = a["first"] + 90 * 1440; O = O[O.i >= born].reset_index(drop=True); D = len(a["c"]) // 1440 + 1; ix = pd.to_datetime(a["t0"] * 60, unit="s") + pd.to_timedelta(np.arange(D), unit="D"); F = book.cs.funding(ix, [c])[c]; out = {}
    for th in (0, 20e-4):
        for n, lag, mk in (("base", 1, 9.5e-4), ("lag 2", 2, 9.5e-4), ("twice", 1, 19e-4)):
            k = sim.walk(a, O, th, lag); d = sim.days(a, k, F, mk); out[th, n] = d.gross - d.fee - d.fund
            if n == "base": q = k[k.em >= 0].copy(); q["coin"] = c; q["when"] = q.em + a["t0"]; q["dip"] = [q_.side * ((a["l"][q_.em:q_.xm + 1].min() if q_.side > 0 else a["h"][q_.em:q_.xm + 1].max()) / q_.ep - 1) for q_ in q.itertuples()]; out[th, "trades"] = q
    return c, out, pd.Series((np.arange(D) * 1440 >= born) * 1.0, index=ix)
if __name__ == "__main__":
    res = {}
    what = sys.argv[1] if len(sys.argv) > 1 else "B"
    for v in ((("B", ("k", 4, 4)), ("B", ("k", 3, 4))) if what == "B" else (("C", c_falls.V["k4 half"]), ("D", c_falls.V["k4 half"]))):
        with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, [(c, v) for c in book.COINS]))
        L = pd.DataFrame({c: l for c, _, l in R}).fillna(0)
        for th in (0, 20e-4):
            P = {n: pd.DataFrame({c: o[th, n] for c, o, _ in R}).fillna(0) for n in ("base", "lag 2", "twice")}; d = {n: x.sum(axis=1).div(L.sum(axis=1).replace(0, np.nan)).dropna() for n, x in P.items()}; b = d["base"]; b = b[(b != 0).idxmax():]; T = pd.concat([o[th, "trades"] for _, o, _ in R]); big = P["base"][["BTC", "ETH"]].mean(axis=1)[b.index]; top = b.nlargest(10); net = (T.g - T.fee) * T["size"]
            o = {"base": book.st(b), "without its 10 best days": book.st(b.drop(top.index)), "share of the gain in its 10 best days %": round(100 * float(top.sum() / b.sum())), "coins that earn": f"{int((P['base'].sum() > 0).sum())} of {P['base'].shape[1]}", "BTC and ETH alone": book.st(big), "live one minute later": book.st(d["lag 2"]), "market orders at 19 bps": book.st(d["twice"]),
                 "fills": len(T), "separate hours with a fill": int((T.when // 60).nunique()), "separate days": int((T.when // 1440).nunique()), "the 5 best days": {str(k.date()): round(100 * v, 2) for k, v in top.head(5).items()}, "the 5 worst days": {str(k.date()): round(100 * v, 2) for k, v in b.nsmallest(5).items()},
                 "a year, % of the account": round(36500 * float(b.mean()), 1), "worst fall after the fill, middle and 1 in 20, %": [round(100 * float(T.dip.quantile(x)), 1) for x in (.5, .05)], "gain by side, after costs, bps, and its t by day": {n: [book.bps(net[m].sum() / T["size"][m].sum()), round(float((lambda x: x.sum() / (x ** 2).sum() ** .5)(net[m].groupby(T.when[m] // 1440).sum())), 2)] for n, m in (("purchases", T.side > 0), ("sales", T.side < 0))}}
            E = pd.concat([pd.Series(T["size"].to_numpy(), index=T.when), pd.Series(-T["size"].to_numpy(), index=T.when + (T.xm - T.em).clip(lower=1))]).groupby(level=0).sum().cumsum() / L.sum(axis=1).max()
            o["most money at work at once, % (and 1 fill-minute in 100)"] = [round(100 * float(E.max()), 1), round(100 * float(E.quantile(.99)), 1)]
            res[f"{v[0]} {v[1]}, {'a tick' if th == 0 else '20 bps'} beyond"] = o
    for k, o in res.items(): print(k); [print("   ", a, b) for a, b in o.items()]
    (sim.HERE / f"{what.lower()}_check{'' if book.FOLDER == 'choose' else '_perp'}.json").write_text(json.dumps(res, indent=1) + "\n")
