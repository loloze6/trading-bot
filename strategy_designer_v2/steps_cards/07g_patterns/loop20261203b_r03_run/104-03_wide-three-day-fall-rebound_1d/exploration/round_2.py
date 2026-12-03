import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        grid_all = []; feats = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, h, l = b["close"], b["high"], b["low"]
            fwd = c.shift(-H) / c - 1
            pos = np.arange(len(b))
            grid_all.append(fwd[(pos % H == 0) & fwd.notna()])
            d = pd.DataFrame({
                "fwd": fwd, "pos": pos,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r3": c / c.shift(3) - 1,
                "r5": c / c.shift(5) - 1,
                "rng3": (h.rolling(3).max() - l.rolling(3).min()) / (h - l).rolling(20).mean(),
                "rng5": (h.rolling(5).max() - l.rolling(5).min()) / (h - l).rolling(20).mean(),
                "rng1": (h - l) / (h - l).rolling(20).mean(),
                "near20": c / h.rolling(20).max() - 1,
                "reg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
            })
            d["coin"] = coin; d["win"] = w
            d["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            feats.append(d)
        drift = pd.concat(grid_all).mean()
        for d in feats:
            d["ex"] = d["fwd"] - drift
            rows.append(d)
    D = pd.concat(rows)
    R = D[D["reg"] & D["ex"].notna()].copy()

    def slope_t(sub, x):
        sub = sub[sub[x].notna()]
        if len(sub) < 10: return (np.nan, np.nan, len(sub))
        X = np.column_stack([np.ones(len(sub)), sub[x].values])
        y = sub["ex"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for _, idx in pd.Series(np.arange(len(sub))).groupby(sub["day"].values):
            s = X[idx.values].T @ e[idx.values]
            S += np.outer(s, s)
        V = XtXi @ S @ XtXi
        return (beta[1], beta[1] / np.sqrt(V[1, 1]), len(sub))

    out = {}
    tab = []
    for off in range(H):
        G = R[(R["pos"] % H) == off]
        up = G[G["r3"] >= 0]; dn = G[G["r3"] < 0]
        for name, sub, x in [("rng3|up", up, "rng3"), ("rng3|dn", dn, "rng3"), ("rng3|all", G, "rng3"),
                             ("rng5|up5", G[G["r5"] >= 0], "rng5"), ("near20", G, "near20"),
                             ("rng1|up", up, "rng1")]:
            b, t, n = slope_t(sub, x)
            tab.append({"off": off, "test": name, "slope": b, "t": t, "n": n})
    T = pd.DataFrame(tab)
    out["by_offset"] = T.pivot(index="test", columns="off", values="t")
    out["n_by_offset"] = T.pivot(index="test", columns="off", values="n")
    G0 = R[(R["pos"] % H) == 0]
    up = G0[G0["r3"] >= 0].copy()
    up["q"] = pd.qcut(up["rng3"].rank(method="first"), 3, labels=False)
    out["up_rng3_terc"] = up.groupby("q").agg(n=("ex", "size"), lo=("rng3", "min"), hi=("rng3", "max"), mean_ex=("ex", lambda s: 100*s.mean()))
    out["up_rng3_by_coin_rho"] = up.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g["rng3"], g["ex"])[0]}))
    out["up_rng3_by_year_rho"] = up.groupby("yr").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g["rng3"], g["ex"])[0] if len(g) > 3 else np.nan}))
    # partial: rng3 controlling rng1 among up
    upn = up.dropna(subset=["rng3", "rng1"])
    X = np.column_stack([np.ones(len(upn)), upn["rng3"], upn["rng1"]])
    beta, *_ = np.linalg.lstsq(X, upn["ex"].values, rcond=None)
    out["up_multi_beta_rng3_rng1"] = f"{beta[1]:.4f} {beta[2]:.4f} n={len(upn)}"
    # book: days in position vs mean daily return
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin))
    DD = pd.concat(dd)
    out["book_daily_ret_summary"] = DD["book_return"].describe()
    return out
