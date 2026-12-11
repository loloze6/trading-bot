def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r20 = c / c.shift(20) - 1
            rng = (b["high"] - b["low"]) / c
            vr = b["volume"] / b["volume"].rolling(60, min_periods=20).median()
            rr = rng / rng.rolling(60, min_periods=20).mean()
            clim = vr * rr
            down = (c < c.shift(1)).astype(float)
            climd = clim * down  # climax only on down days
            cm10 = clim.rolling(10, min_periods=5).max()
            cm20 = clim.rolling(20, min_periods=5).max()
            cmd20 = climd.rolling(20, min_periods=5).max()
            vmax20 = vr.rolling(20, min_periods=5).max()
            # days since the largest clim in last 20
            def dsince(x):
                return len(x) - 1 - int(np.nanargmax(x)) if np.isfinite(x).any() else np.nan
            ds = clim.rolling(20, min_periods=5).apply(dsince, raw=True)
            for h in (5, 10, 20):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({
                    "coin": coin, "w": w, "h": h,
                    "r20": r20.iloc[idx].values, "fwd": fwd.iloc[idx].values,
                    "trend": b["regime_trend"].iloc[idx].values,
                    "agit": b["regime_agitation"].iloc[idx].values,
                    "cm10": cm10.iloc[idx].values, "cm20": cm20.iloc[idx].values,
                    "cmd20": cmd20.iloc[idx].values, "vmax20": vmax20.iloc[idx].values,
                    "ds": ds.iloc[idx].values,
                    "year": pd.to_datetime(b["timestamp"]).dt.year.iloc[idx].values,
                    "day": pd.to_datetime(b["timestamp"]).dt.floor("D").iloc[idx].values,
                })
                rows.append(d)
    df = pd.concat(rows).dropna(subset=["fwd"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    df["reg"] = df["trend"].astype(str) + " " + df["agit"].astype(str)
    def summ(g):
        n = len(g); m = g["ex"].mean()
        dd = g.groupby("day")["ex"].sum()
        t = m / (dd.std() * np.sqrt(len(dd)) / n) if len(dd) > 2 and dd.std() > 0 else np.nan
        return pd.Series({"n": n, "mean_ex": m, "mean_fwd": g["fwd"].mean(), "t_day": t})
    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 15: return pd.Series({"n": len(g), "slope": np.nan, "t": np.nan})
        X = np.log(g[x].clip(lower=1e-6)); y = g["ex"]
        r = stats.linregress(X, y)
        # day-clustered t
        e = y - (r.intercept + r.slope * X); xd = X - X.mean()
        s = (xd * e).groupby(g["day"].values).sum()
        G = len(s); var = (s**2).sum() / (xd**2).sum()**2 * G / max(G - 1, 1)
        return pd.Series({"n": len(g), "slope": r.slope, "t": r.slope / np.sqrt(var)})
    out = {}
    weak = df[df["r20"] < 0]
    for reg in ["falling calm", "falling agitated"]:
        g = weak[weak["reg"] == reg]
        tab = {}
        for h in (5, 10, 20):
            for x in ["cm10", "cm20", "cmd20", "vmax20"]:
                tab[(h, x)] = slope(g[g["h"] == h], x)
        out[f"{reg}: slope of ex on log(climax measure)"] = pd.DataFrame(tab).T
    fallw = weak[weak["trend"] == "falling"]
    tab = {}
    for h in (5, 10, 20):
        tab[(h, "cm20")] = slope(fallw[fallw["h"] == h], "cm20")
    out["falling any agit, weak: slope on log cm20"] = pd.DataFrame(tab).T
    g = weak[(weak["reg"] == "falling calm") & (weak["h"] == 10)].copy()
    g["clq"] = pd.qcut(g["cm20"], 3, labels=False, duplicates="drop")
    out["fc h10 climax tercile x window"] = g.groupby(["w", "clq"]).apply(summ)
    out["fc h10 climax tercile x year"] = g.groupby(["year", "clq"])["ex"].agg(["count", "mean"])
    g["dsq"] = pd.cut(g["ds"], [-1, 4, 9, 14, 20])
    out["fc h10 by days since largest climax"] = g.groupby("dsq").apply(summ)
    out["fc h10 r20 by climax tercile"] = g.groupby("clq")["r20"].agg(["mean", "median"])
    g20 = weak[(weak["reg"] == "falling calm") & (weak["h"] == 20)].copy()
    g20["clq"] = pd.qcut(g20["cm20"], 3, labels=False, duplicates="drop")
    out["fc h20 climax tercile"] = g20.groupby("clq").apply(summ)
    # all falling calm bars (not only weak) slope on cm20, h10
    allfc = df[(df["reg"] == "falling calm") & (df["h"] == 10)]
    out["fc all h10 slope on log cm20"] = slope(allfc, "cm20")
    return out
