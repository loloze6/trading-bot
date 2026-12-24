"""The author's own code (signals.py, walk.py of branch study-1m-learning-20261223, copied outside git, read first), its positions judged by MY prices and MY counting.
Its hours are my candles in its format (BCH from 2019-11 only, as its fetch). AUTHOR=folder VENV_PYTHON author.py"""
import os, sys; A = os.environ["AUTHOR"]; os.environ["LEARN_CACHE"] = A; os.environ["JOBS"] = "1"; sys.path.insert(0, A)
from base import *
import signals as S, walk as W
P = candles()
P["c"].loc[:"2019-11-28 09:00", "BCH"] = np.nan
for c in COINS:
    d = pd.DataFrame({"open": P["o"][c], "high": P["h"][c], "low": P["l"][c], "close": P["c"][c], "value": P["q"][c], "trades": P["n"][c], "taker": P["tq"][c]}).set_axis(IDX - pd.Timedelta(hours=1)); d[d.close.notna()].to_pickle(f"{A}/hours/{c}.pkl")
X, b = S.build(COINS); Q = W.Q
def part(q): s, w, *_ = W.walk("trees", 4, X, b, b["close"], quarters=q); k = slice(q[0], q[1] - pd.Timedelta("1h")); return s[k], w[k]
g = Parallel(4)(delayed(part)(Q[i:i + 2]) for i in range(len(Q) - 1)); size, way = (pd.concat([x[j] for x in g]).reindex(b["close"].index) for j in (0, 1))
pos = W.rule((size * way * b["s"] * 2).where(b["age"] >= 2160)); pos.index = pos.index + pd.Timedelta(hours=1); pos = pos.reindex(IDX).fillna(0); pos.to_pickle(D / "author_pos.pkl")
live = P["c"].notna() & (P["c"].notna().cumsum() >= 2160); fu = funding(); L = pd.read_pickle(D / "fills.pkl"); close = P["c"].ffill(limit=6); mine = hold((lambda t: t[0] * t[1])(pd.read_pickle(D / "said.pkl")))
s = lambda p, px, **a: score(p, px.pct_change(fill_method=None), live, fund=fu, **a)[1]
f = lambda n: L[n].fillna(L["w15"]).fillna(close)
print("signals", len(X), "same way as my rebuild when both are in", round(float((pos * mine)[(pos != 0) & (mine != 0)].stack().gt(0).mean()), 3))
for l in range(5): print("close, late", l, s(pos, close, late=l), "before costs", s(pos, close, late=l, cost=0)["sharpe"])
for n in ("m1", "m2", "m5", "m15"): print(n, {c: (r["sharpe"], r["t_week"]) for c in (9.5, 15, 20) for r in [s(pos, f(n), cost=c * 1e-4)]}, "gross", s(pos, f(n))["gross_bps"])
kc = pd.DataFrame(np.nan, IDX, COINS); ko = kc.copy()
for c in COINS: d = pd.read_csv(LOCAL / f"kraken_{c}USD_1h.csv", usecols=["timestamp", "open", "close"], index_col="timestamp"); d = d[d.index < "2022-01-01"]; d.index = pd.to_datetime(d.index); kc[c] = d.close.reindex(IDX - pd.Timedelta(hours=1)).to_numpy(); ko[c] = d.open.reindex(IDX).to_numpy()
kl = live & kc.ffill(limit=24).notna(); bn = live; posb = pos; live = kl; pos = pos.where(kl, 0)     # only coins with a Kraken price
for n, px in (("Kraken last trade", kc.ffill(limit=24)), ("Kraken first trade after the signal", ko.bfill(limit=24))): print(n, {c: (r["sharpe"], r["t_week"]) for c in (9.5, 15, 20) for r in [s(pos, px, cost=c * 1e-4)]}, "gross", s(pos, px)["gross_bps"])
live, pos = bn, posb; m = pos.where(live).mean(axis=1); print("the common bet", s(live.mul(m, axis=0).astype(float), close))
ent = (pos != pos.shift()) & (pos != 0); ent.iloc[-14:] = False; i, j = np.nonzero(ent.to_numpy()); sg = pos.to_numpy()[i, j]; lp = np.log(f("m1").to_numpy()); wk = pd.Series(IDX[i]).dt.to_period("W")
for h in range(10): x = pd.Series(sg * (lp[i + h + 1, j] - lp[i + h, j]) * 1e4); n = x.groupby(wk).agg(["sum", "size"]).fillna(0); a = n["sum"].sum() / n["size"].sum(); se = np.sqrt(((n["sum"] - a * n["size"]) ** 2).sum()) / n["size"].sum(); print("hour", h + 1, "after entry, from minute 1: bps", round(a, 1), "+-", round(se, 1))
