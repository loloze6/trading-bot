def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            rng = (h - l)
            b["cl"] = (c - l) / rng.replace(0, np.nan)
            b["r1"] = c / c.shift(1) - 1
            vol20 = b["r1"].rolling(20, min_periods=10).std()
            b["range_rel"] = (rng / c) / vol20
            b["volu_rel"] = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            b["lvr"] = np.log(b["volu_rel"])
            b["f2"] = c.shift(-2) / c - 1
            b["f1"] = c.shift(-1) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b)
    a = pd.concat(rows, ignore_index=True)
    rc = a[a["rc"]]
    out = {}
    # grid 2, both offsets for robustness
    for off in [0, 1]:
        g = rc[(rc["pos"] % 2 == off)].dropna(subset=["f2", "cl", "volu_rel"])
        g = g.assign(clT=pd.qcut(g["cl"], 3, labels=["lo", "mid", "hi"]),
                     vT=pd.qcut(g["volu_rel"], 3, labels=["lowV", "midV", "hiV"]))
        tab = g.pivot_table(index="clT", columns="vT", values="f2", aggfunc="mean") * 100
        cnt = g.pivot_table(index="clT", columns="vT", values="f2", aggfunc="count")
        out[f"off{off}_cl_x_vol_mean_pct"] = tab.round(3)
        out[f"off{off}_cl_x_vol_count"] = cnt
        # regression f2 on cl and lvr, day clustered via day sums of residual-free approach: simple OLS t
        X = np.column_stack([np.ones(len(g)), g["cl"], g["lvr"], g["cl"] * g["lvr"]])
        y = g["f2"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ beta
        s2 = res @ res / (len(y) - 4)
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        out[f"off{off}_ols_cl_lvr_inter"] = pd.DataFrame({"beta": beta, "t": beta / se}, index=["c", "cl", "lvr", "cl_x_lvr"]).round(4)
    g = rc[(rc["pos"] % 2 == 0)].dropna(subset=["f2", "cl"])
    # cl effect per window group and per coin (spearman)
    def sp(d):
        if len(d) < 15: return pd.Series({"n": len(d), "rho": np.nan, "hi_minus_lo_pct": np.nan})
        q = pd.qcut(d["cl"], 3, labels=False, duplicates="drop")
        return pd.Series({"n": len(d), "rho": stats.spearmanr(d["cl"], d["f2"]).correlation,
                          "hi_minus_lo_pct": (d[q == 2]["f2"].mean() - d[q == 0]["f2"].mean()) * 100})
    out["cl_by_coin"] = g.groupby("coin").apply(sp).round(3)
    out["cl_by_year"] = g.groupby("year").apply(sp).round(3)
    out["cl_by_window"] = g.groupby("win").apply(sp).round(3)
    # day-clustered t of slope of f2 on cl (demeaned)
    gg = g.copy(); gg["x"] = gg["cl"] - gg["cl"].mean(); gg["y"] = gg["f2"] - gg["f2"].mean()
    beta = (gg["x"] * gg["y"]).sum() / (gg["x"] ** 2).sum()
    gg["e"] = gg["x"] * (gg["y"] - beta * gg["x"])
    ds = gg.groupby("day")["e"].sum()
    se = np.sqrt((ds ** 2).sum()) / (gg["x"] ** 2).sum()
    out["cl_slope_dayclustered"] = pd.Series({"beta_pct_per_unit": beta * 100, "t": beta / se, "days": len(ds), "n": len(gg)})
    # f1 by cl quintile (next day only) on all rc bars grid1
    g1 = rc.dropna(subset=["f1", "cl"])
    q = pd.qcut(g1["cl"], 5, labels=False)
    out["f1_by_cl_quint_pct"] = (g1.groupby(q)["f1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 100)).round(3)
    # volu_rel alone, low volume quintiles f2 by window halves
    gv = rc[(rc["pos"] % 2 == 0)].dropna(subset=["f2", "volu_rel"])
    gv = gv.assign(q=pd.qcut(gv["volu_rel"], 5, labels=False), half=np.where(gv["year"] <= 2019, "early", "late"))
    out["vol_quint_by_half_pct"] = (gv.pivot_table(index="q", columns="half", values="f2", aggfunc="mean") * 100).round(3)
    return out
