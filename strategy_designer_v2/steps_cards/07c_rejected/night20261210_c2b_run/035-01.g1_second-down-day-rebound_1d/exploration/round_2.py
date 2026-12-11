def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s30 = r.rolling(30, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "year": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r": r, "prev": r.shift(1), "z": -r / s30, "s30": s30,
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            for h in [1, 2, 3]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["pos"] = np.arange(len(b))
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in [1, 2, 3]:
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(D.groupby("coin")[f"f{h}"].mean())
    out = {}
    fa = D[(D.trend == "falling") & (D.agit == "agitated")].copy()
    dn = fa[(fa.r < 0) & fa.z.notna()].copy()
    dn["kind"] = np.where(dn.prev < 0, "after_down", "after_up")

    def clus(g, col, xcol="z"):
        g = g[g[col].notna() & g[xcol].notna()]
        if len(g) < 8: return pd.Series({"n": len(g)})
        X = np.column_stack([np.ones(len(g)), g[xcol].values]); y = g[col].values
        b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b
        XtXi = np.linalg.inv(X.T @ X); M = np.zeros((2, 2))
        for _, idx in pd.Series(range(len(g)), index=g["day"].values).groupby(level=0):
            s = X[idx.values].T @ e[idx.values]; M += np.outer(s, s)
        V = XtXi @ M @ XtXi; G = g["day"].nunique()
        V *= G / max(G - 1, 1) * (len(g) - 1) / (len(g) - 2)
        return pd.Series({"n": len(g), "days": G, "mean_bps": g[col].mean() * 1e4,
                          "slope_bps": b[1] * 1e4, "slope_t_cl": b[1] / np.sqrt(V[1, 1])})
    res = {}
    for k, g in dn.groupby("kind"):
        for h in [1, 2, 3]:
            res[(k, h)] = clus(g, f"x{h}")
    out["clustered"] = pd.DataFrame(res).T
    # test's forecast vs raw z on second down days
    ad = dn[dn.kind == "after_down"]
    out["fc_vs_z"] = pd.Series({"corr_fc_z": ad[["fc", "z"]].corr().iloc[0, 1],
                                "share_fc_pos": (ad.fc > 0).mean(),
                                "n_fc_pos_all_fa": (fa.fc > 0).sum(),
                                "share_fc_pos_on_up_days": (fa[fa.r > 0].fc > 0).mean(),
                                "slope_t_on_fc": clus(ad, "x1", "fc").get("slope_t_cl", np.nan)})
    # forecast>0 bars split by day type
    fp = fa[fa.fc > 0].copy()
    fp["dtype"] = np.where(fp.r < 0, np.where(fp.prev < 0, "down_after_down", "down_after_up"), "up_or_flat")
    out["fc_pos_by_daytype"] = fp.groupby("dtype").agg(n=("x1", "size"), x1_bps=("x1", lambda s: s.mean() * 1e4))
    ad = ad.copy(); ad["zq"] = pd.qcut(ad.z, 3, labels=False)
    out["after_down_terciles"] = ad.groupby("zq").agg(z=("z", "mean"), n=("x1", "size"),
        x1_bps=("x1", lambda s: s.mean() * 1e4), x2_bps=("x2", lambda s: s.mean() * 1e4))
    out["after_down_coin_x2"] = ad.groupby("coin").apply(lambda g: clus(g, "x2"))
    out["after_down_year_x2"] = ad.groupby("year").apply(lambda g: clus(g, "x2"))
    # non-overlapping 2-day grid
    g2 = dn[dn.pos % 2 == 0]
    out["grid2_all_down_x2"] = clus(g2, "x2")
    out["grid2_after_down_x2"] = clus(g2[g2.kind == "after_down"], "x2")
    # 2-day fall as situation
    fa2 = fa.copy(); fa2["z2"] = -((1 + fa2.r) * (1 + fa2.prev) - 1) / (fa2.s30 * np.sqrt(2))
    dd = fa2[(fa2.r < 0) & (fa2.prev < 0) & fa2.z2.notna()]
    out["two_day_fall_x2"] = pd.DataFrame({h: clus(dd, f"x{h}", "z2") for h in [1, 2, 3]}).T
    return out
