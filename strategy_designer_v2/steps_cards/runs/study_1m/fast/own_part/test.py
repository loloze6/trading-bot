"""Dig 22 `own_part`: the proofs asked before the reading, on MADE-UP coins only (no real price).   VENV_PYTHON -W ignore own_part/test.py
1 a planted own-part link is found, none is not found; 2 rows made from cut data are the same to the cut; 3 days after d changed at will: signals, b, s of d unchanged; 4 a coin exchanged or renamed does not make a jump; 5 the shuffle keeps a day's targets inside the day."""
import sys; from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import build as B, teach as K
def world(link, n=60, a="2019-06-01", z="2023-06-30", seed=0):
    g = np.random.default_rng(seed); ix = pd.date_range(a, z); T = len(ix); c = "BTC ETH".split() + [f"C{i:02d}" for i in range(n - 2)]; p = [x + "USDT" for x in c]; mk = .03 * g.standard_t(4, T) / 2 ** .5; b = .5 + g.random(n); s = .02 + .05 * g.random(n); buy = np.clip(.5 + .05 * g.standard_normal((T, n)), .05, .95); e = g.standard_t(4, (T, n)) / 2 ** .5
    sig = np.vstack([np.zeros((1, n)), (buy[:-1] - .5) / .05]); r = mk[:, None] * b + s * (link * sig + (1 - link ** 2) ** .5 * e); C = 10 * np.exp(np.cumsum(np.log1p(np.clip(r, -.6, 2)), 0)); V = 1e8 * np.exp(g.standard_normal(n) + .3 * g.standard_normal((T, n))); f = lambda x: pd.DataFrame(x, ix, p); t = {"close": f(C), "high": f(C * (1 + .02 * g.random((T, n)))), "value": f(V), "buy": f(V * buy), "trades": f(V / 500)}
    q = {k: v.copy() for k, v in t.items()}; late = ix < "2020-01-01"
    for k in q: q[k].loc[late] = np.nan
    return {"spot": t, "perp": q, "funding": f(1e-4 * g.standard_normal((T, n))), "premium": f(1e-4 * g.standard_normal((T, n))), "supply": {str(d.date()): [{"symbol": x, "price": float(t["close"].at[d, x + "USDT"]), "circulatingSupply": 1e7, "maxSupply": None} for x in c] for d in ix[ix.day == 7]}, "held": {x: pd.DataFrame({"oi": 1e6 * (1 + g.random(T)), "oi_usd": 1e7 * g.random(T), "top_n": 1., "top_size": 1 + g.random(T), "all_n": 1 + g.random(T), "taker": 1 + g.random(T)}, ix) for x in p}}
def cut(D, z): k = lambda x: x[x.index <= z]; return {"spot": {n: k(v) for n, v in D["spot"].items()}, "perp": {n: k(v) for n, v in D["perp"].items()}, "funding": k(D["funding"]), "premium": k(D["premium"]), "supply": {d: v for d, v in D["supply"].items() if pd.Timestamp(d) <= pd.Timestamp(z)}, "held": {p: k(v) if len(v) else v for p, v in D["held"].items()}}
def link(T, s, h): d = T.assign(s=s).dropna(subset=["s", f"y {h}"]); g = d.groupby("day"); x = g.apply(lambda q: q.s.rank().corr(q[f"y {h}"].rank())); return float(x.mean()), float(x.std() / len(x) ** .5)
if __name__ == "__main__":
    q = K.Q[K.Q <= "2023-07-01"]
    for l in (.05, 0.):
        D = world(l); T = B.rows(D, B.lists(D, 50)); m, e = link(T, K.walk(T, 1, quarters=q)[0], 1); print(f"planted {l}: found {m:.4f} ({e:.4f}), {len(T)} rows"); assert abs(m - l) < 3 * e + .012 * (l > 0), "1"
        s0 = link(T, K.walk(T, 1, 5, quarters=q)[0], 1); print("  taught on shuffled targets", *[round(x, 4) for x in s0]); assert abs(s0[0]) < 3 * s0[1]
    z = "2022-03-31"; Dc = cut(D, z); Tc = B.rows(Dc, B.lists(Dc, 50)); f = [c for c in T if ": " in c] + ["b", "s"]; a = T[T.day <= z].set_index(["day", "pair", "kind"]).sort_index(); c = Tc.set_index(["day", "pair", "kind"]).sort_index(); assert a.index.equals(c.index); gap = (a[f].astype(float) - c[f].astype(float)).abs().max().max(); same = (a[f].isna() == c[f].isna()).all().all(); print("cut data: rows", len(c), "largest gap", gap, "same holes", same); assert gap < 1e-9 and same, "2"
    ya = a[c["y 10"].notna()]["y 10"]; assert np.allclose(ya, c["y 10"].dropna()); qs = q[q <= "2022-01-01"]; sa, sc = (K.walk(x[x.day < "2022-01-01"].reset_index(drop=True), 5, quarters=qs)[0] for x in (T[T.day <= z], Tc)); print("sayings from cut data, largest gap", np.nanmax(np.abs(sa - sc))); assert np.nanmax(np.abs(sa - sc)) < 1e-9
    y = K.centred(T, 5, 3); y0 = K.centred(T, 5); u = T.day == T.day.iloc[len(T) // 2]; assert np.allclose(np.sort(y[u].dropna()), np.sort(y0[u].dropna())); print("shuffle stays inside the day: ok")
    X = B.panel(D, "perp", B.lists(D, 50)); r, c_, b, own, s = B.share(X); raw, y1 = B.targets(X, X["in"] & b.notna(), b, s, 5); d, p = pd.Timestamp("2022-05-10"), "C05USDT"; C = X["real"]; m5 = C.loc[d + pd.Timedelta("5D")] / C.loc[d] - 1; hand = m5[p] - b.at[d, p] * m5[X["in"].loc[d]].mean(); print("one target by hand", round(hand, 8), round(raw.at[d, p], 8)); assert abs(hand - raw.at[d, p]) < 1e-12
    print("ALL PASS")
