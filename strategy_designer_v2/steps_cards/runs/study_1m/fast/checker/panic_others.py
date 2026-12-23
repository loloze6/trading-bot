"""Is panic_worst15 a matter of its 20 coins, all still listed in 2026? The rule unchanged on the coins of the time, dead ones included.   CACHE=DIR VENV_PYTHON panic_others.py -> panic_others.json
Written before the result (2026-12-24). Each month's list = the 50 USDT pairs with the most dollars traded over the 30 days before the month (known then). Three readings, none can replace the candidate:
 all 50; the 50 most traded WITHOUT the 20 coins of the candidate (coins it never saw); the 20 coins alone by this same code (must give about t 3.4).
The candidate's idea is real beyond its coins if the coins it never saw give t 2 or more; it is a choice of coins if they give under 1. Costs 9.5 bps (kind to small coins), funding left out.
Why this can't leak: a month's list uses the days before it; swings and ranks closed bars; a pair that dies is sold at its last price; nothing after 2021 is loaded."""
import json, os, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import panic as P, panic_check as K
A = P.D.parent / "all15"
def load():
    X, V = {}, {}
    for f in sorted(A.glob("*.pkl")): d = pd.read_pickle(f); d = d[:"2021-12-31 23:59"]; X[f.stem[:-4]] = d.close.astype("float32"); V[f.stem[:-4]] = d.dollars.resample("D").sum()
    if "BCC" in X: X["BCH"] = pd.concat([X.pop("BCC"), X["BCH"]]); V["BCH"] = pd.concat([V.pop("BCC"), V["BCH"]]).groupby(level=0).sum(); X["BCH"] = X["BCH"][~X["BCH"].index.duplicated()]
    C = pd.DataFrame(X); return C.reindex(pd.date_range(C.index[0], C.index[-1], freq="15min")), pd.DataFrame(V)
def lists(V, drop, top):
    v = V.drop(columns=[c for c in V if c in drop]).rolling(30, min_periods=30).sum().shift(1); return {m: set(v.loc[m.start_time].dropna().nlargest(top).index) for m in pd.period_range("2017-10", "2021-12", freq="M")}
def test(a):
    name, drop, only, late = a; C, V = load(); own = {p.stem for p in P.D.glob("*.pkl")}; C = C[[c for c in C if (c in own) == only or not (only or drop)]]; L = None if only else lists(V, own if drop else set(), 50)
    if L: cols = sorted(set().union(*L.values())); C = C[cols]; m = C.index.to_period("M"); U = pd.DataFrame(np.array([[c in L.get(q, ()) for c in cols] for q in m.unique()])[m.factorize()[0]], C.index, cols)
    else: U = C.ffill().notna()
    S = C.where(U); lr = np.log(C.ffill(limit=96)).diff(); mk = lr.where(U).mean(axis=1); q = 16; e = mk.rolling(q).sum() / (mk.rolling(2880, min_periods=1920).std() * 4) <= -3; z = np.log(C.ffill(limit=96) / C.ffill(limit=96).shift(q)) / (lr.rolling(2880, min_periods=1920).std() * 4)
    k = z.where(U & C.notna()).where(e, axis=0); N = k.notna().sum(axis=1); w = (1 - 2 * k.rank(axis=1).sub(1).div(N - 1, axis=0)).where(N >= 4).ffill(limit=95).fillna(0)
    live = C.ffill().notna() & C[::-1].ffill()[::-1].notna(); p = w.shift(late).fillna(0).where(C.notna()).ffill().fillna(0).where(live, 0); h = p.shift(1).fillna(0); r = C.ffill().pct_change(fill_method=None).where(live).fillna(0); n = (U & live).sum(axis=1).clip(lower=1)
    g = (h * r).sum(axis=1) / n; t = h.diff().abs().sum(axis=1) / n; x = g - 9.5e-4 * t; d = P.daily(x, w); dead = [c for c in C if C[c].last_valid_index() < pd.Timestamp("2021-12-30")]; held = h.abs().sum(axis=1) > 0; num = (held & ~held.shift(1, fill_value=False)).cumsum(); b = x.where(held | held.shift(1, fill_value=False)).groupby(num).sum()[1:]
    return name, {"t": P.t(d), "sharpe": P.sh(d), "by year": {int(y): P.sh(v) for y, v in d.groupby(d.index.year) if v.std() > 0}, "earned a dollar traded, bps": round(1e4 * float(g.sum() / t.sum()), 1), "t by panic": P.t(b), "panics": len(b), "coins seen": C.shape[1], "of them dead by the end of 2021": len(dead), "gain of the dead ones, points": round(100 * float(((h * r)[dead].sum(axis=1) / n).sum()), 1), "gain in all before costs, points": round(100 * float(g.sum()), 1)}
if __name__ == "__main__":
    J = [("the 20 coins", 0, True, 0), ("the 50 most traded", 0, False, 0), ("50 without the 20", 1, False, 0), ("50 without the 20, 15 min late", 1, False, 1)]
    with ProcessPoolExecutor(2) as ex: out = dict(ex.map(test, J))
    for k, v in out.items(): print(k, v)
    P.Path(__file__).with_name("panic_others.json").write_text(json.dumps(out, indent=1) + "\n")
