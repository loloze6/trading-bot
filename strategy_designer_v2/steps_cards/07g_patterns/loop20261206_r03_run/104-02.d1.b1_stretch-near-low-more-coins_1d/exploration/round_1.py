def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    coinmean = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            for i in range(0, n - H, H):
                allr.append(c[i + H] / c[i] - 1)
        coinmean[coin] = np.mean(allr) if allr else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r = c.pct_change()
            sd20 = r.rolling(20).std()
            hi3 = h.rolling(3).max(); lo3 = l.rolling(3).min()
            stretch = (hi3 - lo3) / c / sd20
            loc = (c - (hi3 + lo3) / 2) / (hi3 - lo3)
            rng1 = (h - l) / c / sd20
            ret3 = c / c.shift(3) - 1
            ret20 = c / c.shift(20) - 1
            ret1 = r
            sd5 = r.rolling(5).std(); volratio = sd5 / sd20
            hi20 = h.rolling(20).max(); dist_hi20 = c / hi20 - 1
            vol20 = b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean()
            n = len(c)
            for i in range(0, n - H, H):
                if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "agitated":
                    continue
                fwd = c.iloc[i + H] / c.iloc[i] - 1
                rows.append(dict(coin=coin, w=w, wk=pd.Timestamp(b.loc[i, "timestamp"]).weekday(),
                                 yr=pd.Timestamp(b.loc[i, "timestamp"]).year,
                                 ex=fwd - coinmean[coin], fwd=fwd, stretch=stretch.iloc[i], loc=loc.iloc[i],
                                 rng1=rng1.iloc[i], ret3=ret3.iloc[i], ret20=ret20.iloc[i], ret1=ret1.iloc[i],
                                 volratio=volratio.iloc[i], dhi20=dist_hi20.iloc[i], vol20=vol20.iloc[i],
                                 fc=b.loc[i, "forecast"]))
    d = pd.DataFrame(rows)
    out = {"n cases rising agitated": len(d), "mean ex all": d["ex"].mean(),
           "t ex all": stats.ttest_1samp(d["ex"].dropna(), 0).statistic}
    def q(col, k=5):
        x = d.dropna(subset=[col, "ex"]).copy()
        x["q"] = pd.qcut(x[col].rank(method="first"), k, labels=False)
        g = x.groupby("q").agg(lo=(col, "min"), hi=(col, "max"), n=("ex", "size"), mean=("ex", "mean"),
                               sd=("ex", "std"))
        g["t"] = g["mean"] / (g["sd"] / np.sqrt(g["n"]))
        sl = stats.linregress(x[col], x["ex"])
        g["slope_t_all"] = sl.slope / sl.stderr
        return g.drop(columns="sd")
    for col in ["stretch", "loc", "rng1", "ret3", "ret1", "ret20", "volratio", "dhi20", "vol20"]:
        out["q " + col] = q(col)
    # stretch split by loc half
    x = d.dropna(subset=["stretch", "loc"]).copy()
    x["sq"] = pd.qcut(x["stretch"].rank(method="first"), 3, labels=False)
    x["upper"] = (x["loc"] >= 0).astype(int)
    out["stretch x upper"] = x.groupby(["upper", "sq"])["ex"].agg(["size", "mean"])
    out["by year"] = d.groupby("yr")["ex"].agg(["size", "mean"])
    out["by weekday"] = d.groupby("wk")["ex"].agg(["size", "mean"])
    out["by coin"] = d.groupby("coin")["ex"].agg(["size", "mean"])
    return out
