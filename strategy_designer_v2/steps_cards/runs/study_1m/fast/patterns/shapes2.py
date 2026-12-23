"""The machine's shapes, second round: only the trades worth their cost (direction 4, part B). Written and committed BEFORE any result (2026-12-24).
  VENV_PYTHON -W ignore patterns/shapes2.py test | run
WHY: round one's nearest shapes at 1 h say something real on Binance too (timing t 6.1, 5.0 one hour late) but are worth 27 bps a trade against 19 paid: they fail on the cost (t 2.3). They
were traded whatever the gain expected, and looked at only every 6 hours.
THE RULES, 1 h bars, the 24-bar shape, 200 nearest past shapes, 6 bars to follow: shapes.py's, unchanged. E = the average outcome of the 200 minus that of all past shapes, turned back into a
fraction by the coin's present swing: the gain expected over 6 hours.
- pay6     decided every 6 hours; a trade only if shapes.py's 2 errors hold AND |E| is 19 bps or more (in and out); held 6 hours.
- pay1     E read every hour; enters on the same two conditions; holds until E changes sign (or until an entry the other way).
- large1   pay1, entering only when direction 1's forecast puts the next 4 hours in the largest fifth (crossing 4 of CROSSINGS.md).
- volume1  pay1, the shape made of the 24 closes AND the 24 volumes (log of the volume against its 100-bar average, divided by its own usual swing): two halves of equal weight.
4 variants: 165 + 4 = 169, still under 300. THE BAR: 3.6 after costs, one bar late, 3 of 4 years, on Kraken's prices (fast.panel) AND on Binance's, each source with its own past shapes.
EXPECTED: pay6 and pay1 near t 3 on Binance; the hourly look should help most since the gain fades within hours. If all fail on Binance, what shapes say is too small at this cost and goes to
direction 2 as one more signal (E, hour by hour).
Why this can't leak: as shapes.py (a month's library holds only outcomes closed before the month); the volume average ends at the deciding bar; large_moves is fitted on earlier years."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent / "scales/share")]
import numpy as np, pandas as pd, candles, large_moves as lm, run_beliefs as R, checks; from beliefs import fast
N, F, K, PAY = 24, 6, 200, 19e-4; NAMES = ("pay6", "pay1", "large1", "volume1")
def data(px, volume):
    """every hour of every coin: where, the shape, what followed, the swing over 6 bars, and when what followed was closed"""
    W, X, Y = [], [], []; I = px["close"].index; h = pd.Timedelta(hours=fast.H[px["bar"]])
    for c in px["close"]:
        s = px["close"][c].dropna()
        if len(s) < 200: continue
        l = np.log(s.values); d = pd.Series(np.diff(l, prepend=np.nan)).rolling(100).std().values; v = px["volume"][c].reindex(s.index).fillna(0); v = np.log1p(v / v.rolling(100).mean()).values; vd = pd.Series(v).rolling(100).std().values
        t = np.arange(len(l)); t = t[(t >= 200 + N) & (d > 0) & (vd > 0)]; x = np.stack([l[t - j] - l[t] for j in range(1, N + 1)], 1) / d[t][:, None] / N ** .5
        if volume: vm = pd.Series(v).rolling(100).mean().values; z = np.stack([v[t - j] - vm[t] for j in range(N)], 1) / vd[t][:, None]; x = np.concatenate([x, z * .5 ** .5], 1)       # a closes' number has about half the squared size of a volumes' one: this makes the halves equal
        e = t + F; ok = e < len(l); y = np.full(len(t), np.nan); y[ok] = np.clip((l[e[ok]] - l[t[ok]]) / d[t[ok]] / F ** .5, -5, 5); over = np.full(len(t), np.datetime64("2100-01-01"), "datetime64[ns]"); over[ok] = (s.index[e[ok]] + h).values
        W.append(pd.DataFrame({"coin": c, "at": s.index[t], "known": s.index[t] + h, "over": over, "swing": d[t] * F ** .5, "lib": I.get_indexer(s.index)[t] % F == 0})); X.append(x.astype("f4")); Y.append(y)
    return pd.concat(W, ignore_index=True), np.concatenate(X), np.concatenate(Y)
def expected(px, volume=False):
    """E (a fraction) and its errors from 0, hour x coin"""
    w, x, y = data(px, volume); E, U = np.full(len(w), np.nan), np.full(len(w), np.nan); m = w.known.dt.to_period("M"); base = w.lib.values & ~np.isnan(y); over = w.over.values
    for a in m.unique():
        L = base & (over <= a.start_time.to_datetime64())
        if L.sum() < 1000: continue
        X, Y = x[L], y[L]; n2 = (X ** 2).sum(1); mu = Y.mean(); q = np.flatnonzero(m == a)
        for p in np.array_split(q, len(q) // 400 + 1): i = np.argpartition(n2 - 2 * x[p] @ X.T, K, axis=1)[:, :K]; v = Y[i]; g = v.mean(1) - mu; U[p] = g / (v.std(1) / K ** .5); E[p] = g
    E = E * w.swing.values; f = lambda z: pd.Series(z, pd.MultiIndex.from_arrays([w["at"], w.coin])).unstack().reindex(index=px["close"].index, columns=px["close"].columns); return f(E), f(U)
def position(name, E, U, px):
    go = (np.sign(E).where((U.abs() >= 2) & (E.abs() >= PAY), 0)).fillna(0)
    if name == "pay6": k = np.arange(len(E)) % F == 0; return go.where(pd.Series(k, E.index), np.nan).ffill(limit=F - 1).fillna(0)
    if name == "large1": go = go.where(lm.largest(lm.expected(px, 4)).reindex_like(go).fillna(False).astype(bool), 0)
    g, e = go.values, np.nan_to_num(E.values); out = np.zeros_like(g); s = np.zeros(g.shape[1])
    for t in range(len(g)): s = np.where(g[t] != 0, g[t], np.where(e[t] * s < 0, 0, s)); out[t] = s
    return pd.DataFrame(out, E.index, E.columns)
def job(a):
    src, volume = a; px = checks.get(src, "1h"); E, U = expected(px, volume); O = []
    for n in (("volume1",) if volume else NAMES[:3]): p = position(n, E, U, px); j = fast.judge(p, px, n, save=False, verbose=False); O.append({"name": n, "prices": src, **checks.short(j, p, px), "judge": j})
    E.astype("f4").to_pickle(Path.home() / f"shapes_E_{src}{'_volume' if volume else ''}.pkl"); return O
if __name__ == "__main__":
    if sys.argv[1] == "test":
        px = R.made_up("1h", 5000); E, U = expected(px, True); cut = 3700; E2, U2 = expected(R.cut(px, cut), True); assert E2.notna().sum().sum() > 1000 and np.allclose(E.iloc[:cut].values, E2.values, equal_nan=True, atol=1e-7), "later bars change an earlier saying"
        for n in ("pay6", "pay1"): p = position(n, E, U, px); print(n, "on random prices, timing t", R.timing(p, px, 0) if (p != 0).any().any() else "no trade")
        print("later bars cut: nothing before changed")
    if sys.argv[1] == "run":
        with ProcessPoolExecutor(4) as ex: O = sum(ex.map(job, [("binance", False), ("kraken", False), ("binance", True), ("kraken", True)]), [])
        (HERE / "results/shapes2.json").write_text(json.dumps(O) + "\n")
        for o in O: print(o["name"], o["prices"], *(f"| {k} {o[k]}" for k in ("sharpe", "t", "late", "double cost", "right", "bps before", "after", "trades a day", "timing t", "passes")), "|", list(o["years"].values()))
