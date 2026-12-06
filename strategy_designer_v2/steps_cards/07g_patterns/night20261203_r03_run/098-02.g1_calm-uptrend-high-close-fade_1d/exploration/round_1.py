def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]; v = b["volume"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=10).std()
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "cloc": (c - l) / (h - l).replace(0, np.nan),
                "r1z": r1 / sd20,
                "r3z": c.pct_change(3) / (sd20 * np.sqrt(3)),
                "r5z": c.pct_change(5) / (sd20 * np.sqrt(5)),
                "r10z": c.pct_change(10) / (sd20 * np.sqrt(10)),
                "r20z": c.pct_change(20) / (sd20 * np.sqrt(20)),
                "rngz": ((h - l) / c) / ((h - l) / c).rolling(20, min_periods=10).mean(),
                "volz": v / v.rolling(20, min_periods=10).mean(),
                "dhi20": c / c.rolling(20, min_periods=10).max() - 1,
                "dma20": c / c.rolling(20, min_periods=10).mean() - 1,
                "upday_run": (r1 > 0).astype(int).groupby((r1 <= 0).cumsum()).cumsum(),
                "vol_ratio": sd20 / r1.rolling(60, min_periods=30).std(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "f2": c.shift(-2) / c - 1,
                "f5": c.shift(-5) / c - 1,
                "alloc": b["postRebalance_current_allocation"],
            })
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    # drifts over all windows per coin (non-overlapping)
    out = {}
    res = {}
    for H, col in [(2, "f2"), (5, "f5")]:
        g = d[d["pos"] % H == 0].copy()
        drift = g.groupby("coin")[col].mean()
        g["ex"] = g[col] - g["coin"].map(drift)
        g = g[g["rc"]]
        for feat in ["cloc", "r1z", "r3z", "r5z", "r10z", "r20z", "rngz", "volz", "dhi20", "dma20", "upday_run", "vol_ratio"]:
            gg = g[[feat, "ex"]].dropna()
            sl = stats.linregress(gg[feat], gg["ex"])
            res[(H, feat)] = {"n": len(gg), "slope_t": sl.slope / sl.stderr, "corr": sl.rvalue,
                              "q1_ex%": 100 * gg[gg[feat] <= gg[feat].quantile(.2)]["ex"].mean(),
                              "q5_ex%": 100 * gg[gg[feat] >= gg[feat].quantile(.8)]["ex"].mean()}
        if H == 2:
            out["h2_rc_n"] = len(g); out["h2_rc_meanex%"] = 100 * g["ex"].mean()
            out["h2_wd"] = g.groupby("wd")["ex"].agg(["count", "mean"])
            out["h2_coin"] = g.groupby("coin")["ex"].agg(["count", "mean"])
            out["h2_win"] = g.groupby("win")["ex"].agg(["count", "mean"])
    out["features"] = pd.DataFrame(res).T
    return out
