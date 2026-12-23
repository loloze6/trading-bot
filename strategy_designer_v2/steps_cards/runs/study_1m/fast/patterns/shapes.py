"""Patterns found by the machine (direction 4, part B). Written and committed BEFORE any result (2026-12-24).
  VENV_PYTHON -W ignore patterns/shapes.py test | run
THE RULES
- A shape: the last 24 closes against the last one, in the coin's own usual swing (deviation of its last 100 moves x root of 24), so one shape is the same at 1 h, 4 h, 1 day and on any coin.
- What followed: the move of the next 6 bars, in the same unit, cut at 5. Shapes are taken every 6 bars, so two of one coin never share what followed.
- alike_own    at each decision the 200 past shapes of the same scale nearest to today's (straight distance): their average outcome, minus the average outcome of all past shapes; long if that
               is 2 or more of its own errors above 0, short if under -2; held 6 bars.
- alike_all    the same, the past shapes of the three scales together (the operator's fractal idea: a shape seen at one scale speaks for the others).
- groups       each 1 January, 40 groups of shapes (k-means) made of all past shapes of the three scales; a group is traded in its past way at this scale if that is 2 errors or more from the average.
- 3 x 3 scales = 9 variants. No opposite way: the machine finds the way itself. Nothing is traded before 1,000 past shapes. The bar is beliefs.py's: 3.6.
TESTS: made-up prices at random give nothing (|t| before costs under 3); a pattern planted in them is found; and beside each real result, the same chain with the past outcomes dealt at
random among the shapes (5 deals, 4 h, alike_all): it must give nothing, or the chain is wrong.
Why this can't leak: at each month's start (each year's for groups) the library keeps only shapes whose 6 following bars were closed by then; the shape itself ends at the deciding bar."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import numpy as np, pandas as pd, run_beliefs as R; from beliefs import fast
N, F, K, G = 24, 6, 200, 40; BARS = ("1h", "4h", "1d")
def shapes(px):
    """rows: coin, deciding bar, when what followed was closed, the shape, what followed (nan when not yet over)"""
    W, X, Y = [], [], []; I = px["close"].index; step = pd.Timedelta(hours=fast.H[px["bar"]])
    for c in px["close"]:
        s = px["close"][c].dropna()
        if len(s) < 200: continue
        l = np.log(s.values); r = np.diff(l, prepend=np.nan); d = pd.Series(r).rolling(100).std().values; k = I.get_indexer(s.index); t = np.arange(len(l)); t = t[(t >= 100 + N) & (k % F == 0) & (d > 0)]      # the same bars for every coin
        X.append(np.stack([l[t - j] - l[t] for j in range(1, N + 1)], 1) / d[t][:, None] / N ** .5); e = t + F; ok = e < len(l); y = np.full(len(t), np.nan); y[ok] = np.clip((l[e[ok]] - l[t[ok]]) / d[t[ok]] / F ** .5, -5, 5); Y.append(y)
        end = np.full(len(t), np.datetime64("2100-01-01"), "datetime64[ns]"); end[ok] = (s.index[e[ok]] + step).values; W.append(pd.DataFrame({"coin": c, "at": s.index[t], "known": (s.index[t] + step), "over": end}))
    return pd.concat(W, ignore_index=True), np.concatenate(X).astype("f4"), np.concatenate(Y)
def decide(kind, bar, data, seed=None):
    """+1, -1, 0 for each shape of this scale"""
    w, x, y = data[bar]; out = np.zeros(len(w)); L = [bar] if kind == "alike_own" else list(data); lw = pd.concat([data[b][0].assign(b=b) for b in L], ignore_index=True); lx, ly = np.concatenate([data[b][1] for b in L]), np.concatenate([data[b][2] for b in L])
    over, own = lw.over.values, (lw.b == bar).values; when = w.known.dt.to_period("Y" if kind == "groups" else "M"); g = np.random.default_rng(seed)
    for m in when.unique():
        q = np.flatnonzero(when == m); a = over <= m.start_time.to_datetime64(); a &= ~np.isnan(ly)
        if a.sum() < 1000: continue
        X, Y, O = lx[a], ly[a], own[a]
        if seed is not None: Y = g.permutation(Y)
        if kind == "groups":
            from sklearn.cluster import MiniBatchKMeans
            km = MiniBatchKMeans(G, random_state=0, n_init=3, batch_size=4096).fit(X); f, z = km.labels_, km.predict(x[q])
            if O.sum() < 1000: continue
            for j in range(G):
                v = Y[O & (f == j)]
                if len(v) >= 30: u = (v.mean() - Y[O].mean()) / (v.std() / len(v) ** .5); out[q[z == j]] = np.sign(u) * (abs(u) >= 2)
        else:
            n2 = (X ** 2).sum(1); mu = Y.mean()
            for p in np.array_split(q, len(q) // 500 + 1): i = np.argpartition(n2 - 2 * x[p] @ X.T, K, axis=1)[:, :K]; v = Y[i]; u = (v.mean(1) - mu) / (v.std(1) / K ** .5); out[p] = np.sign(u) * (abs(u) >= 2)
    return out
def position(w, s, px):
    p = pd.DataFrame(np.nan, px["close"].index, px["close"].columns)
    for c, i in w.groupby("coin").groups.items(): p.loc[w["at"][i], c] = s[i]
    return p.ffill(limit=F - 1).fillna(0)
PX = DATA = None
def load(px=None):
    global PX, DATA; PX = px or {b: fast.panel(b) for b in BARS}; DATA = {b: shapes(PX[b]) for b in PX}
def one(a):
    kind, bar, seed = a; w = DATA[bar][0]; s = decide(kind, bar, DATA, seed); p = position(w, s, PX[bar]); o = {"kind": kind, "bar": bar, "seed": seed, "decided, of 100": round(100 * float((s != 0).mean()), 1), "timing t": [R.timing(p, PX[bar], 0), R.timing(p, PX[bar], 1)] if (s != 0).any() else None}
    if seed is None: o["judge"] = fast.judge(p, PX[bar], f"{kind} {bar}", save=False, verbose=False); o["passes"] = R.passes(o["judge"]) if (s != 0).any() else False
    return o
if __name__ == "__main__":
    import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
    if sys.argv[1] == "test":
        plain = {b: R.made_up(b, 6000, seed=i) for i, b in enumerate(("4h", "1h"))}; planted = {b: dict(v) for b, v in plain.items()}; g = np.random.default_rng(5)
        for b, v in planted.items():       # planted: every 12 bars, six small rises then the next six bars go up a little, or the mirror
            C = np.log(v["close"].ffill()); r = C.diff().fillna(0).values.copy(); sd = r[:, 0].std()
            for t in range(120, len(r) - 12, 12): u = g.choice((-1, 0, 1)); r[t - 5:t + 1] = r[t - 5:t + 1] * .3 + u * sd; r[t + 1:t + 7] += u * .5 * sd
            v["close"] = pd.DataFrame(np.exp(np.cumsum(r, 0)) * 9000, C.index, C.columns)
        for n, d in (("random", plain), ("planted", planted)):
            load(d)
            for k in ("alike_own", "alike_all", "groups"): o = one((k, "4h", None)); print(n, k, "decided", o["decided, of 100"], "timing t", o["timing t"])
            w, x, y = DATA["4h"]; cutpx = R.cut(d["4h"], 4000); w2, x2, y2 = shapes(cutpx); m = w["at"].isin(w2["at"]); assert np.allclose(x[m.values], x2), "a shape changed when later bars are cut"
            s1 = decide("alike_own", "4h", {"4h": (w, x, y)}); s2 = decide("alike_own", "4h", {"4h": (w2, x2, y2)}); assert np.array_equal(s1[m.values], s2), "a decision changed when later bars are cut"
        print("later bars cut: no earlier shape or decision changed")
    if sys.argv[1] == "run":
        load(); print({b: len(DATA[b][0]) for b in BARS}, flush=True); jobs = [(k, b, None) for b in BARS for k in ("alike_own", "alike_all", "groups")] + [("alike_all", "4h", s) for s in range(5)]
        with ProcessPoolExecutor(4) as ex: O = list(ex.map(one, jobs))
        (HERE / "results").mkdir(exist_ok=True); (HERE / "results/shapes.json").write_text(json.dumps(O, indent=0) + "\n")
        for o in O:
            j = o.get("judge", {}); a, l = j.get("as decided", {}), j.get("1 bar late", {}); print(o["kind"], o["bar"], "" if o["seed"] is None else f"dealt at random {o['seed']}", "| decided", o["decided, of 100"], "| timing t", o["timing t"], "| sharpe, t", a.get("sharpe"), a.get("t"), "| late", l.get("sharpe"), "| right", a.get("right, of 100"), "| bps", a.get("gain a trade before costs, bps of its size"), a.get("after costs"), "| passes", o.get("passes"))
