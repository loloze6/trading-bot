def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; rng = (b["high"] - b["low"]) / c
            b["r1"] = c.pct_change()
            b["rr1"] = rng / rng.rolling(20).mean()
            b["rr3"] = rng.rolling(3).mean() / rng.rolling(20).mean()
            b["ret20"] = c / c.shift(20) - 1
            b["ret5"] = c / c.shift(5) - 1
            b["clv"] = ((c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan))
            b["vr"] = b["volume"] / b["volume"].rolling(20).mean()
            b["r1z"] = b["r1"] / b["r1"].rolling(20).std()
            b["vol20"] = b["r1"].rolling(20).std()
            b["fwd"] = c.shift(-H) / c - 1
            b["pos"] = np.arange(len(b))
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["coin"] = coin; b["win"] = w
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    g = df[(df["pos"] % H == 0) & df["fwd"].notna()].copy()
    g["ex"] = g["fwd"] - g.groupby("coin")["fwd"].transform("mean")
    cc = g[g["cc"]].copy()
    out = {"n grid all": len(g), "n grid choppy calm": len(cc),
           "cc mean excess": cc["ex"].mean(), "cc t": stats.ttest_1samp(cc["ex"], 0).statistic}
    def bucket(d, col, q=5):
        d = d[d[col].notna()].copy()
        d["b"] = pd.qcut(d[col].rank(method="first"), q, labels=False)
        r = d.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=("ex", "size"),
                               mean_ex=("ex", "mean"), mean_fwd=("fwd", "mean"))
        r["t"] = d.groupby("b")["ex"].apply(lambda x: stats.ttest_1samp(x, 0).statistic)
        return r
    for col in ["rr1", "rr3", "r1", "r1z", "ret20", "ret5", "clv", "vr", "vol20"]:
        out["cc by " + col] = bucket(cc, col)
    pos20 = cc[cc["ret20"] > 0]; neg20 = cc[cc["ret20"] <= 0]
    out["cc ret20>0 by rr3"] = bucket(pos20, "rr3", 4)
    out["cc ret20<=0 by rr3"] = bucket(neg20, "rr3", 4)
    out["cc weekday"] = cc.groupby("wd")["ex"].agg(["size", "mean"])
    out["cc by window"] = cc.groupby("win")["ex"].agg(["size", "mean"])
    # spearman correlations
    sp = {}
    for col in ["rr1", "rr3", "r1", "r1z", "ret20", "ret5", "clv", "vr", "vol20"]:
        d = cc[[col, "ex"]].dropna()
        rho, p = stats.spearmanr(d[col], d["ex"]); sp[col] = (rho, p, len(d))
    out["cc spearman"] = pd.DataFrame(sp, index=["rho", "p", "n"]).T
    # book days in cc
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            d = d.copy()
            d["cc"] = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")).values[:len(d)] if len(b) == len(d) else np.nan
            d["alloc"] = b["postRebalance_current_allocation"].values[:len(d)] if len(b) == len(d) else np.nan
            d["next"] = d["coin_return"].shift(-1)
            d["coin"] = coin
            dl.append(d)
    dd = pd.concat(dl, ignore_index=True)
    ccd = dd[dd["cc"] == True]
    out["cc days held vs not next coin ret"] = ccd.groupby(ccd["alloc"] > 0)["next"].agg(["size", "mean", "std"])
    return out
