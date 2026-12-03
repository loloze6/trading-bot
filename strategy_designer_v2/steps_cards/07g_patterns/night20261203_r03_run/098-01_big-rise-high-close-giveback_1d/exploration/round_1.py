def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "r1s": r1 / sd30,
                "cl": (c - l) / (h - l).replace(0, np.nan),
                "r5s": (c / c.shift(5) - 1) / (sd30 * np.sqrt(5)),
                "r20s": (c / c.shift(20) - 1) / (sd30 * np.sqrt(20)),
                "dhi20": c / h.rolling(20).max() - 1,
                "ma20gap": (c / c.rolling(20).mean() - 1) / sd30,
                "volratio": r1.rolling(7).std() / sd30,
                "rng": (h - l) / c / sd30,
                "upstreak": (r1 > 0).astype(int).groupby((r1 <= 0).cumsum()).cumsum(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "f2": c.shift(-2) / c - 1,
                "f5": c.shift(-5) / c - 1,
                "alloc": b["postRebalance_current_allocation"],
                "bkr": b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows, non-overlapping grids
    for hz in (2, 5):
        g = d[d["pos"] % hz == 0]
        dr = g.groupby("coin")["f%d" % hz].mean()
        d["x%d" % hz] = d["f%d" % hz] - d["coin"].map(dr)
    rc = d[d["rc"]]
    out["rc coin-days, share all"] = pd.Series({"rc": len(rc), "share": len(rc) / len(d)})
    def tab(feat, hz=2, q=5):
        g = rc[(rc["pos"] % hz == 0)].dropna(subset=[feat, "x%d" % hz])
        g = g.assign(b=pd.qcut(g[feat].rank(method="first"), q, labels=False))
        res = g.groupby("b").agg(fmean=(feat, "mean"), n=("x%d" % hz, "size"),
                                 mean=("x%d" % hz, "mean"), sd=("x%d" % hz, "std"))
        res["t"] = res["mean"] / (res["sd"] / np.sqrt(res["n"]))
        rho, p = stats.spearmanr(g[feat], g["x%d" % hz])
        res.loc["spearman", "mean"] = rho; res.loc["spearman", "t"] = p
        return res.round(4)
    for f in ["r1s", "cl", "r5s", "r20s", "dhi20", "ma20gap", "volratio", "rng", "upstreak"]:
        out["2d x " + f] = tab(f, 2)
    for f in ["r5s", "r20s", "ma20gap", "volratio", "dhi20"]:
        out["5d x " + f] = tab(f, 5)
    g = rc[rc["pos"] % 2 == 0].dropna(subset=["x2"])
    wd = g.groupby("wd")["x2"].agg(["size", "mean", "std"])
    wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["size"]))
    out["2d x weekday"] = wd.round(4)
    yw = g.groupby("w")["x2"].agg(["size", "mean"])
    out["2d by window"] = yw.round(4)
    return out
