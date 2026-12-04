def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            h = b["high"].astype(float)
            l = b["low"].astype(float)
            o = b["open"].astype(float)
            v = b["volume"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "fwd": c.shift(-H) / c - 1,
                "ret1": r1,
                "ret5": c / c.shift(5) - 1,
                "ret10": c / c.shift(10) - 1,
                "ret30": c / c.shift(30) - 1,
                "rank30": c.rolling(31).apply(lambda x: (x[:-1] <= x[-1]).mean(), raw=True),
                "dist_hi30": c / c.rolling(30).max() - 1,
                "dist_lo30": c / c.rolling(30).min() - 1,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "width": (h - l) / c.shift(1) / r1.rolling(20).std(),
                "vol20": r1.rolling(20).std(),
                "vol_ratio": r1.rolling(5).std() / r1.rolling(60).std(),
                "vrel": v / v.rolling(20).mean(),
                "body": (c - o) / (h - l).replace(0, np.nan),
                "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek,
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "above200": np.nan,
            })
            # all regime bars, global coin drift from all grid points
            f["pos"] = np.arange(len(f))
            f["grid"] = f["pos"] % H == 0
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    g = d[d["grid"] & d["fwd"].notna()]
    drift = g.groupby("coin")["fwd"].mean()
    usual = g.groupby("coin")["fwd"].std()
    g = g.assign(ex=g["fwd"] - g["coin"].map(drift))
    gr = g[g["reg"]].copy()
    out = {}
    out["cases"] = pd.Series({"regime grid cases": len(gr), "all grid cases": len(g),
                              "regime mean ex %": gr["ex"].mean() * 100,
                              "regime t": stats.ttest_1samp(gr["ex"], 0).statistic})
    feats = ["ret1", "ret5", "ret10", "ret30", "rank30", "dist_hi30", "dist_lo30", "clv",
             "width", "vol20", "vol_ratio", "vrel", "body"]
    res = []
    for ft in feats:
        x = gr[[ft, "ex"]].dropna()
        if len(x) < 30:
            continue
        rho, p = stats.spearmanr(x[ft], x["ex"])
        q = pd.qcut(x[ft].rank(method="first"), 5, labels=False)
        m = x.groupby(q)["ex"].mean() * 100
        lo = x.loc[q == 0, "ex"]; hi = x.loc[q == 4, "ex"]
        tt = stats.ttest_ind(hi, lo, equal_var=False).statistic
        res.append([ft, len(x), round(rho, 3), round(p, 4)] + list(m.round(2)) + [round(tt, 2)])
    out["quintiles in regime (ex 5d %, Q1..Q5, t Q5-Q1)"] = pd.DataFrame(
        res, columns=["feat", "n", "rho", "p", "Q1", "Q2", "Q3", "Q4", "Q5", "tQ5-Q1"])
    # same features outside regime for contrast
    go = g[~g["reg"]]
    res2 = []
    for ft in feats:
        x = go[[ft, "ex"]].dropna()
        rho, p = stats.spearmanr(x[ft], x["ex"])
        res2.append([ft, len(x), round(rho, 3), round(p, 4)])
    out["outside regime spearman"] = pd.DataFrame(res2, columns=["feat", "n", "rho", "p"])
    out["weekday in regime"] = gr.groupby("wd")["ex"].agg(["count", "mean"]).assign(mean=lambda z: z["mean"] * 100)
    out["by coin in regime"] = gr.groupby("coin")["ex"].agg(["count", "mean"]).assign(mean=lambda z: z["mean"] * 100)
    out["by window in regime"] = gr.groupby("win")["ex"].agg(["count", "mean"]).assign(mean=lambda z: z["mean"] * 100)
    # book: largest gain/loss days
    dd = []
    for coin, ws in data["days"].items():
        for w, x in ws.items():
            dd.append(x.assign(coin=coin, win=w))
    dd = pd.concat(dd, ignore_index=True)
    dd = dd[dd["book_return"].notna()]
    out["book day ret by coin"] = dd.groupby("coin")["book_return"].agg(["count", "mean", "std"])
    return out
