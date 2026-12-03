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
            rng = (h - l)
            loc = (h - c) / rng.replace(0, np.nan)
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "loc": loc,
                "ret1z": r1 / sd30,
                "rngz": (rng / c) / sd30,
                "ret5z": (c / c.shift(5) - 1) / (sd30 * np.sqrt(5)),
                "ret20z": (c / c.shift(20) - 1) / (sd30 * np.sqrt(20)),
                "ret10z": (c / c.shift(10) - 1) / (sd30 * np.sqrt(10)),
                "volratio": sd30 / r1.rolling(120, min_periods=60).std(),
                "upper_wick": (h - np.maximum(o, c)) / rng.replace(0, np.nan),
                "dist_high20": c / h.rolling(20, min_periods=10).max() - 1,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "volz": np.log(b["volume"].replace(0, np.nan)) - np.log(b["volume"].replace(0, np.nan)).rolling(30, min_periods=20).mean(),
                "pos": np.arange(len(b)),
            })
            for H in (1, 2, 3, 5):
                df[f"f{H}"] = c.shift(-H) / c - 1
            df["dist_high20"] = df["dist_high20"] / sd30
            rows.append(df)
    a = pd.concat(rows, ignore_index=True)
    out["rc share of bars"] = a["rc"].mean()
    # drift per coin over all windows on grid 2
    res = {}
    for H in (2, 5):
        g = a[a["pos"] % H == 0].copy()
        drift = g.groupby("coin")[f"f{H}"].mean()
        g["ex"] = g[f"f{H}"] - g["coin"].map(drift)
        g = g[g["rc"]].dropna(subset=["ex"])
        tab = []
        for feat in ["loc", "ret1z", "rngz", "ret5z", "ret10z", "ret20z", "volratio", "upper_wick", "dist_high20", "volz"]:
            s = g.dropna(subset=[feat])
            q = pd.qcut(s[feat], 5, labels=False, duplicates="drop")
            m = s.groupby(q)["ex"].mean()
            rho, p = stats.spearmanr(s[feat], s["ex"])
            tab.append({"H": H, "feat": feat, "n": len(s), "q1": m.iloc[0], "q2": m.iloc[1], "q3": m.iloc[2], "q4": m.iloc[3], "q5": m.iloc[-1], "rho": rho, "p": p})
        res[H] = pd.DataFrame(tab)
    out["H2 quintile excess by feature (rising calm)"] = res[2].round(4)
    out["H5 quintile excess by feature (rising calm)"] = res[5].round(4)
    g = a[(a["pos"] % 2 == 0)].copy()
    drift = g.groupby("coin")["f2"].mean()
    g["ex"] = g["f2"] - g["coin"].map(drift)
    g = g[g["rc"]].dropna(subset=["ex"])
    out["H2 by weekday"] = g.groupby("wd")["ex"].agg(["mean", "count", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    out["H2 by year"] = g.groupby("year")["ex"].agg(["mean", "count"])
    out["H2 by coin"] = g.groupby("coin")["ex"].agg(["mean", "count"])
    out["H2 mean excess all rc, t"] = pd.Series({"mean": g["ex"].mean(), "t": g["ex"].mean()/g["ex"].std()*np.sqrt(len(g)), "n": len(g), "raw_mean": g["f2"].mean()})
    # book daily in rc
    return out
