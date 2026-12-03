import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    out = {}
    frames = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]
            r = c.pct_change()
            sd20 = r.rolling(20).std()
            hi3 = h.rolling(3).max(); lo3 = l.rolling(3).min()
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "rng3": (hi3 - lo3) / c / sd20,
                "loc3": (c - lo3) / (hi3 - lo3),
                "r3z": (c / c.shift(3) - 1) / sd20,
                "dhi20": c / h.rolling(20).max() - 1,
                "alloc": b["postRebalance_current_allocation"],
                "f1": c.shift(-1) / c - 1,
                "f3": c.shift(-3) / c - 1,
                "f5": c.shift(-5) / c - 1,
            })
            frames.append(f)
    A = pd.concat(frames)
    out["n_ra_bars"] = int(A["ra"].sum())
    out["ra_by_coin_win_count"] = A[A["ra"]].groupby("coin")["win"].nunique()
    for H, col in [(1, "f1"), (3, "f3"), (5, "f5")]:
        res = {}
        for off in range(H):
            g = A[(A["pos"] % H == off) & A["ra"]].dropna(subset=[col, "rng3", "r3z", "dhi20", "loc3"])
            dr = g.groupby("coin")[col].mean()
            g = g.assign(ex=g[col] - g["coin"].map(dr))
            for v in ["rng3", "r3z", "dhi20", "loc3"]:
                q = pd.qcut(g[v].rank(method="first"), 3, labels=False)
                t = stats.ttest_ind(g.loc[q == 2, "ex"], g.loc[q == 0, "ex"], equal_var=False)
                res[(v, off)] = [len(g), g.loc[q == 2, "ex"].mean() - g.loc[q == 0, "ex"].mean(), t.statistic]
        out[f"h{H}_offsets"] = pd.DataFrame(res, index=["n", "hi_minus_lo", "t"]).T
    # rng3 within up-closes vs down-closes at h1 (every bar)
    g = A[A["ra"]].dropna(subset=["f1", "rng3", "r3z"])
    g = g.assign(up=g["r3z"] > 0)
    for u in [True, False]:
        s = g[g["up"] == u]
        rho, p = stats.spearmanr(s["rng3"], s["f1"])
        out[f"h1_spearman_rng3_up{u}"] = f"n={len(s)} rho={rho:.3f} p={p:.3f}"
    # book on regime days: position vs next day return by r3z tercile
    g = g.assign(pnl=g["alloc"] * g["f1"])
    q = pd.qcut(g["r3z"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["book_pnl_by_r3z"] = g.groupby(q)[["pnl", "f1", "alloc"]].mean()
    q2 = pd.qcut(g["rng3"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["book_pnl_by_rng3"] = g.groupby(q2)[["pnl", "f1", "alloc"]].mean()
    return out
