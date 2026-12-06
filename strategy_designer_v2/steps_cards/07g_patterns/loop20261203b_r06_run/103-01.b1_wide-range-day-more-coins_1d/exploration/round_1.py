def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = (h - l) / c.shift(1)
            b["rr"] = (h - l) / (h - l).rolling(20, min_periods=10).mean()
            b["clv"] = (c - l) / (h - l).replace(0, np.nan)
            b["r1"] = c / c.shift(1) - 1
            b["r5p"] = c / c.shift(5) - 1
            b["r20p"] = c / c.shift(20) - 1
            b["vol20"] = b["r1"].rolling(20, min_periods=10).std()
            b["dd20"] = c / c.rolling(20, min_periods=10).max() - 1
            b["volr"] = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            b["gap"] = o / c.shift(1) - 1
            b["fwd"] = c.shift(-H) / c - 1
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            g = b.iloc[::H].copy()
            g = g[g["fwd"].notna()]
            g["coin"] = coin; g["win"] = w
            rows.append(g)
    G = pd.concat(rows)
    G["ex"] = G["fwd"] - G.groupby("coin")["fwd"].transform("mean")
    R = G[G["inreg"]].copy()
    out = {"n_inreg_grid": len(R), "mean_ex_inreg": R["ex"].mean(),
           "t_ex_inreg": stats.ttest_1samp(R["ex"], 0).statistic}
    feats = ["rr", "clv", "r1", "r5p", "r20p", "vol20", "dd20", "volr", "gap", "forecast"]
    corr = []
    for f in feats:
        d = R[[f, "ex"]].dropna()
        rho, p = stats.spearmanr(d[f], d["ex"])
        sl = stats.linregress(d[f], d["ex"])
        corr.append({"feat": f, "n": len(d), "spearman": rho, "p": p, "ols_t": sl.slope / sl.stderr})
    out["feature_vs_excess_inreg"] = pd.DataFrame(corr)
    tabs = []
    for f in ["rr", "clv", "r1", "r5p", "r20p", "vol20", "dd20", "volr"]:
        d = R[[f, "ex"]].dropna().copy()
        d["q"] = pd.qcut(d[f], 5, labels=False, duplicates="drop")
        t = d.groupby("q")["ex"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        t["feat"] = f
        tabs.append(t.reset_index())
    out["quintiles"] = pd.concat(tabs)[["feat", "q", "count", "mean", "t"]]
    out["by_weekday"] = R.groupby("wd")["ex"].agg(["count", "mean"])
    out["by_year"] = R.groupby("yr")["ex"].agg(["count", "mean"])
    out["by_coin"] = R.groupby("coin")["ex"].agg(["count", "mean"])
    # all regimes: wide days by regime
    G["reg"] = G["regime_trend"].astype(str) + "_" + G["regime_agitation"].astype(str)
    out["by_regime_all"] = G.groupby("reg")["ex"].agg(["count", "mean"])
    # book daily
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; D.append(d)
    D = pd.concat(D)
    out["book_daily_mean_std"] = D["book_return"].describe()
    return out
