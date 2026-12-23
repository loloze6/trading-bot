"""The machine's shapes, third round: does a longer past to compare with help? (direction 4, part B; asked by the study session). Written and committed BEFORE any result, and before shapes2.py's
results were read (2026-12-24).   VENV_PYTHON -W ignore patterns/shapes3.py test | run       (first: scales/unseen_coins.py fetch)
WHY: a shape was compared with the past of 20 to 25 coins picked because they are alive in 2026. Binance's archive holds about 400 coins to 2021, dead ones included.
THE RULE: shapes2.py's pay1, not one number changed (24-bar shape, 200 nearest, 6 bars to follow, entry at 2 errors and 19 bps expected, held until the expected way changes).
- all       the past shapes of every coin of the archive (each after its first 90 days, dead ones in, the 4 final coins never fetched). ONE variant: 170 with the others.
- ours      the control, not a variant: the same, the past of our 25 coins only.
Both decided and judged on the 25 coins most traded AT THE TIME (scales/at_the_time.py: members of the 30 days before), 2018-08-26 to 2021, Binance spot.
SHOWN: Sharpe, t, one bar late, gain a dollar traded, ours and the others; and how well E ranks what followed (rank correlation, all member hours taken every 6 hours), with no trade in it.
READING: MORE PAST HELPS if `all` ranks better than `ours` AND earns more a dollar traded before costs. If not: the shape carries little, and it is said so. It is a candidate only with t 3.6,
earning one bar late, 3 of 4 years above 0, there; then the neighbours, double cost and Kraken's prices.
EXPECTED: a little better ranking (small coins behave like large ones, louder), not enough to reach 3.6.
Why this can't leak: a month's library holds only outcomes closed before the month; members are chosen on the days before; nothing after 2021-12 is on disk."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent / "scales/share"), str(HERE.parent / "scales")]
import numpy as np, pandas as pd, shapes2 as S, run_beliefs as R; from beliefs import fast
def rows(px, M):
    """the shapes kept: the library's (every 6 bars) and the members' hours; coin by coin, to stay small"""
    W, X, Y = [], [], []
    for c in px["close"]:
        if px["close"][c].notna().sum() < 400: continue
        w, x, y = S.data({"close": px["close"][[c]], "volume": px["value"][[c]], "bar": "1h"}, False); m = M[c].reindex(w["at"]).fillna(False).values.astype(bool); k = w.lib.values | m; w["member"] = m; W.append(w[k]); X.append(x[k]); Y.append(y[k])
    return pd.concat(W, ignore_index=True), np.concatenate(X), np.concatenate(Y)
def nearest(X, n2, Q, k=S.K, piece=60000):
    """the k nearest rows of X to each of Q, the library read by pieces"""
    D, I = [], []
    for a in range(0, len(X), piece): d = n2[a:a + piece] - 2 * Q @ X[a:a + piece].T; j = np.argpartition(d, k, axis=1)[:, :k] if d.shape[1] > k else np.tile(np.arange(d.shape[1]), (len(Q), 1)); D.append(np.take_along_axis(d, j, 1)); I.append(j + a)
    D, I = np.concatenate(D, 1), np.concatenate(I, 1); return np.take_along_axis(I, np.argpartition(D, k, axis=1)[:, :k], 1) if D.shape[1] > k else I
DATA = None
def month(a):
    m, only = a; w, x, y, over, per, ours = DATA; L = w.lib.values & ~np.isnan(y) & (over <= m.start_time.to_datetime64()) & (ours if only else True); q = np.flatnonzero((per == m) & w.member.values)
    if L.sum() < 1000 or not len(q): return q[:0], np.zeros(0), np.zeros(0)
    X, Y = x[L], y[L]; n2 = (X ** 2).sum(1); mu = Y.mean(); E, U = np.zeros(len(q)), np.zeros(len(q))
    for p in np.array_split(np.arange(len(q)), len(q) // 200 + 1): v = Y[nearest(X, n2, x[q[p]])]; g = v.mean(1) - mu; E[p] = g; U[p] = g / (v.std(1) / S.K ** .5)
    return q, E * w.swing.values[q], U
def expected(px, M, only):
    global DATA; w, x, y = rows(px, M); per = w.known.dt.to_period("M"); DATA = (w, x, y, w.over.values, per.values, w.coin.isin(px["ours"]).values)
    with ProcessPoolExecutor(4) as ex: P = list(ex.map(month, [(m, only) for m in sorted(per.unique(), reverse=True)]))
    q, E, U = (np.concatenate(z) for z in zip(*P)); f = lambda z: pd.Series(z, pd.MultiIndex.from_arrays([w["at"].values[q], w.coin.values[q]])).unstack().reindex(index=px["close"].index, columns=px["close"].columns)
    t = pd.DataFrame({"E": E / w.swing.values[q], "y": y[q], "lib": w.lib.values[q]}); t = t[t.lib].dropna(); return f(E), f(U), {"rank correlation": round(float(t.E.corr(t.y, method="spearman")), 4), "cases": len(t), "library at the end": int((w.lib & (w.coin.isin(px["ours"]) | (not only))).sum())}
if __name__ == "__main__":
    if sys.argv[1] == "test":
        px = R.made_up("1h", 4000); px["value"] = px["volume"]; px["ours"] = ["BTC", "ETH", "LTC"]; M = px["close"].notna(); M["ZEC"] = False
        E, U, i = expected(px, M, False); n = 3300; E2, _, _ = expected(R.cut(px, n), M[:n], False); assert E2.notna().sum().sum() > 1000 and np.allclose(E.iloc[:n].values, E2.values, equal_nan=True, atol=1e-6), "later bars change an earlier saying"
        e, _ = S.expected({**px, "close": px["close"].drop(columns="ZEC"), "volume": px["volume"].drop(columns="ZEC")}); e1, _, _ = expected({**px, "close": px["close"].drop(columns="ZEC"), "value": px["value"].drop(columns="ZEC")}, M.drop(columns="ZEC"), False); assert np.allclose(e.values, e1.values, equal_nan=True, atol=1e-6), "not shapes2's answer"
        assert E.ZEC.isna().all(); print("later bars cut: nothing before changed; the same answers as shapes2.py on the same past; random prices rank", i)
    if sys.argv[1] == "run":
        import at_the_time as A; px = A.merged("1h"); M = A.members(px, "1h"); assert not {"ICP", "CVX", "QNT", "MANA"} & set(px["close"]) and px["close"].index[-1] <= pd.Timestamp("2021-12-31 23:00"); O = {}
        for n in ("all", "ours"):
            E, U, i = expected(px, M, n == "ours"); p = S.position("pay1", E, U, px).where(M, 0).where(px["close"].notna()); O[n] = {**i, **A.judge(p, px["close"], M, "1h", set(px["ours"]))}; print(n, O[n], flush=True)
        (HERE / "results/shapes3.json").write_text(json.dumps(O, indent=0, default=str) + "\n")
