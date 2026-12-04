def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        allg = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; op = b["open"]
            fwd = c.shift(-H) / c - 1
            rng = (hi - lo) / c
            mr20 = rng.rolling(20).mean()
            d = pd.DataFrame({
                "fwd": fwd,
                "r1": c / c.shift(1) - 1,
                "r3": c / c.shift(3) - 1,
                "r10": c / c.shift(10) - 1,
                "r20": c / c.shift(20) - 1,
                "span3": (hi.rolling(3).max() - lo.rolling(3).min()) / c / mr20,
                "rng1": rng / mr20,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "clv3": (c - lo.rolling(3).min()) / (hi.rolling(3).max() - lo.rolling(3).min()).replace(0, np.nan),
                "dist_hi20": c / hi.rolling(20).max() - 1,
                "dist_lo20": c / lo.rolling(20).min() - 1,
                "volr": b["volume"] / b["volume"].rolling(20).mean(),
                "vol20": c.pct_change().rolling(20).std(),
                "vol5_20": c.pct_change().rolling(5).std() / c.pct_change().rolling(20).std(),
                "fc": b["forecast"],
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "coin": coin, "win": w,
            })
            g = d.iloc[::H]
            g = g[g["fwd"].notna()]
            allg.append(g)
        G = pd.concat(allg)
        G["drift"] = G["fwd"].mean()
        rows.append(G)
    D = pd.concat(rows)
    D["ex"] = D["fwd"] - D["drift"]
    R = D[D["ra"]].copy()
    out = {}
    out["n rising agitated grid cases"] = len(R)
    out["mean ex / fwd RA"] = pd.Series({"ex": R["ex"].mean(), "fwd": R["fwd"].mean(),
                                         "t_ex": stats.ttest_1samp(R["ex"], 0).statistic})
    feats = ["r1", "r3", "r10", "r20", "span3", "rng1", "clv", "clv3", "dist_hi20", "dist_lo20", "volr", "vol20", "vol5_20"]
    res = []
    for f in feats:
        x = R[[f, "ex"]].dropna()
        sl = stats.linregress(x[f], x["ex"])
        q = pd.qcut(x[f].rank(method="first"), 3, labels=False)
        m = x.groupby(q)["ex"].mean()
        res.append({"feat": f, "n": len(x), "slope_t": sl.slope / sl.stderr, "rho": stats.spearmanr(x[f], x["ex"]).correlation,
                    "low3": m.iloc[0], "mid3": m.iloc[1], "top3": m.iloc[2]})
    out["features vs 5d excess, RA"] = pd.DataFrame(res).round(4)
    # span3 split by up / down 3-day
    res2 = []
    for lab, sub in [("up3", R[R["r3"] > 0]), ("down3", R[R["r3"] <= 0])]:
        x = sub[["span3", "ex"]].dropna()
        sl = stats.linregress(x["span3"], x["ex"])
        res2.append({"grp": lab, "n": len(x), "mean_ex": x["ex"].mean(), "slope_t": sl.slope / sl.stderr})
    out["span3 by 3d direction"] = pd.DataFrame(res2).round(4)
    out["ex by weekday RA"] = R.groupby("wd")["ex"].agg(["count", "mean"]).round(4)
    out["ex by window RA"] = R.groupby("win")["ex"].agg(["count", "mean"]).round(4)
    out["ex by coin RA"] = R.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    # other regimes, r3 & r10 slope for context
    D["reg"] = D["ra"].map({True: "RA", False: "other"})
    return out
