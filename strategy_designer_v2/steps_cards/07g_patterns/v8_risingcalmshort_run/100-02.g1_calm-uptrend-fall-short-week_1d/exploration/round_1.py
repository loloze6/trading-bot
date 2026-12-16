def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            f = pd.DataFrame({"coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"])})
            f["pos"] = np.arange(len(b))
            f["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            f["z1"] = r1 / sd30
            f["z5"] = (c / c.shift(5) - 1) / (sd30 * np.sqrt(5))
            f["z20"] = (c / c.shift(20) - 1) / (sd30 * np.sqrt(20))
            f["dhi20"] = (c / c.rolling(20).max() - 1) / sd30
            f["dhi60"] = (c / c.rolling(60).max() - 1) / sd30
            rng = (b["high"] - b["low"]).astype(float)
            f["cloc"] = ((c - b["low"]) / rng.replace(0, np.nan))
            f["rng_z"] = (rng / c) / sd30
            f["volr"] = b["volume"].astype(float) / b["volume"].astype(float).rolling(30, min_periods=20).mean()
            f["volratio"] = r1.rolling(10).std() / r1.rolling(60).std()
            f["ma50"] = (c / c.rolling(50).mean() - 1) / sd30
            # age of rising calm run
            g = (f["rc"] != f["rc"].shift()).cumsum()
            f["age"] = f.groupby(g).cumcount()
            f["wd"] = f["ts"].dt.weekday
            for h in (1, 5, 10, 20):
                f[f"fr{h}"] = c.shift(-h) / c - 1
            f["alloc"] = b["postRebalance_current_allocation"].astype(float)
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    out["n bars rc"] = int(d["rc"].sum())
    # drift per coin over all windows, per horizon, on grid
    res = {}
    for h in (5, 10, 20):
        grid = d[(d["pos"] % h == 0)].copy()
        drift = grid.groupby("coin")[f"fr{h}"].mean()
        g = grid[grid["rc"]].dropna(subset=[f"fr{h}"]).copy()
        g["ex"] = g[f"fr{h}"] - g["coin"].map(drift)
        g["short_ex"] = -g["ex"]
        res[h] = g
        out[f"rc grid h{h}: n, mean short excess, t"] = f"{len(g)}, {g['short_ex'].mean():.4f}, {stats.ttest_1samp(g['short_ex'],0).statistic:.2f}"
    feats = ["z1", "z5", "z20", "dhi20", "dhi60", "cloc", "rng_z", "volr", "volratio", "ma50", "age"]
    tab = []
    for h, g in res.items():
        for ft in feats:
            x = g[[ft, "short_ex"]].dropna()
            if len(x) < 30: continue
            rho, p = stats.spearmanr(x[ft], x["short_ex"])
            q = pd.qcut(x[ft].rank(method="first"), 5, labels=False)
            m = x.groupby(q)["short_ex"].mean()
            lo = x[q == 0]["short_ex"]; hi = x[q == 4]["short_ex"]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            tab.append({"h": h, "feat": ft, "n": len(x), "rho": round(rho, 3), "p": round(p, 4),
                        "q1": round(m.iloc[0], 4), "q3": round(m.iloc[2], 4), "q5": round(m.iloc[4], 4), "t q5-q1": round(t, 2)})
    out["feature quintiles, short excess"] = pd.DataFrame(tab)
    g = res[5]
    out["h5 short excess by weekday"] = g.groupby("wd")["short_ex"].agg(["count", "mean"])
    out["h5 short excess by window"] = g.groupby("win")["short_ex"].agg(["count", "mean"])
    out["h20 short excess by coin"] = res[20].groupby("coin")["short_ex"].agg(["count", "mean"])
    return out
