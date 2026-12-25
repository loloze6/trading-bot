"""Dig 22 `own_part`: the trees, taught by quarter on the past only.   VENV_PYTHON -W ignore own_part/teach.py real | shuffled SEED   -> /root/own/said_<what>.pkl
Trees: learning/walk.py's settings (200 trees, step 0.03, 15 leaves, 1,000 rows a leaf, half the signals, 70 % of the rows, seed 1). Target: y h less the average of the day's list, cut at +-4. Quarters from 2021-01-01; taught on the days whose outcome ends 2 days or more before the quarter; every max(1, h // 4) th day.
shuffled: the targets are exchanged at random among the coins of the same day before teaching (the reading keeps the true ones): the link must be 0.
Why this can't leak: `end` below; the ranks and targets of build.py."""
import sys, time
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import build as B
Q = pd.date_range("2021-01-01", "2026-10-01", freq="QS")
def trees(): import lightgbm as lgb; return lgb.LGBMRegressor(n_estimators=200, learning_rate=.03, num_leaves=15, min_child_samples=1000, colsample_bytree=.5, subsample=.7, subsample_freq=1, random_state=1, n_jobs=4, verbose=-1, deterministic=True, force_col_wise=True)
def centred(T, h, seed=None):
    y = T[f"y {h}"].copy()
    if seed is not None:
        g = np.random.default_rng(1000 * h + seed); k = y.notna().to_numpy(); v = y.to_numpy()[k]; d = T.day.to_numpy()[k]; o = np.lexsort((g.random(len(v)), d)); p = np.argsort(d, kind="stable"); w = np.empty_like(v); w[p] = v[o]; y = pd.Series(np.nan, T.index); y[k] = w
    return (y - y.groupby(T.day).transform("mean")).clip(-4, 4)
def walk(T, h, seed=None, quarters=Q, keep=False):
    f = [c for c in T if ": " in c]; X = T[f].to_numpy("float32"); y = centred(T, h, seed).to_numpy(); day = T.day; n = (day - day.min()).dt.days.to_numpy(); said = np.full(len(T), np.nan); W, models = {}, []
    for a, b in zip(quarters[:-1], quarters[1:]):
        end = a - pd.Timedelta(days=h + 2); tr = ((day <= end).to_numpy()) & np.isfinite(y) & (n % max(1, h // 4) == 0); te = ((day >= a) & (day < b)).to_numpy()
        if not te.any() or tr.sum() < 3000: continue
        m = trees().fit(X[tr], y[tr]); said[te] = m.predict(X[te]); W[a] = pd.Series(m.booster_.feature_importance("gain"), f); models.append((te, m)) if keep else None
    W = pd.DataFrame(W); return said, W / W.sum(), models
def hidden(T, models):
    """the sayings with one family of signals set to missing at reading"""
    f = [c for c in T if ": " in c]; X = T[f].to_numpy("float32"); out = {}
    for fam in dict.fromkeys(c.split(":")[0] for c in f):
        Z = X.copy(); Z[:, [c.startswith(fam + ":") for c in f]] = np.nan; s = np.full(len(T), np.nan)
        for te, m in models: s[te] = m.predict(Z[te])
        out[fam] = s
    return out
if __name__ == "__main__":
    T = pd.read_pickle(B.O / "rows.pkl"); what = sys.argv[1]; seed = int(sys.argv[2]) if what == "shuffled" else None; O = {}; t0 = time.time()
    for h in B.HS:
        s, W, M = walk(T, h, seed, keep=what == "real"); O[h] = {"said": s, "weights": W}
        if what == "real": O[h]["hidden"] = hidden(T, M)
        print(what, seed, h, f"{time.time() - t0:.0f} s", flush=True)
    pd.to_pickle(O, B.O / f"said_{what}{'' if seed is None else seed}.pkl")
