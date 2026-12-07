def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; r = c.pct_change()
            sd20 = r.rolling(20).std()
            b["rng"] = ((b["high"] - b["low"]) / c) / sd20
            b["ret1"] = r / sd20
            b["clv"] = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["ret5"] = c / c.shift(5) - 1
            b["ret20"] = c / c.shift(20) - 1
            b["depth"] = c / c.rolling(20).max() - 1
            b["volr"] = b["volume"] / b["volume"].rolling(20).mean()
            b["sd20"] = sd20
            b["sdratio"] = sd20 / r.rolling(60).std()
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    # normal drift per coin: all windows grid
    g_all = df[(df["pos"] % H == 0) & df["fwd"].notna()]
    drift = g_all.groupby("coin")["fwd"].mean()
    usual = g_all.groupby("coin")["fwd"].std()
    df["ex"] = df["fwd"] - df["coin"].map(drift)
    df["str"] = df["ex"] / df["coin"].map(usual)
    ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
    g = df[ra & (df["pos"] % H == 0) & df["ex"].notna()].copy()
    out = {"n grid cases RA": len(g), "mean ex RA all grid": g["ex"].mean(),
           "t ex RA": stats.ttest_1samp(g["ex"], 0).statistic}
    def bucket(col, q=4):
        x = g.dropna(subset=[col]).copy()
        x["b"] = pd.qcut(x[col], q, labels=False, duplicates="drop")
        t = x.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=("ex", "size"),
                               mean_ex=("ex", "mean"), sd=("ex", "std"))
        t["t"] = t["mean_ex"] / (t["sd"] / np.sqrt(t["n"]))
        hi = x[x["b"] == x["b"].max()]["ex"]; lo = x[x["b"] == 0]["ex"]
        t.loc["top-bottom welch t", "mean_ex"] = stats.ttest_ind(hi, lo, equal_var=False).statistic
        return t.round(4)
    for col in ["forecast", "rng", "ret1", "clv", "ret5", "ret20", "depth", "volr", "sdratio"]:
        out["q " + col] = bucket(col)
    # spearman correlations
    sp = {}
    for col in ["forecast", "rng", "ret1", "clv", "ret5", "ret20", "depth", "volr", "sdratio", "sd20"]:
        x = g.dropna(subset=[col])
        rr, p = stats.spearmanr(x[col], x["ex"]); sp[col] = (round(rr, 4), round(p, 4), len(x))
    out["spearman vs ex5"] = pd.DataFrame(sp, index=["rho", "p", "n"]).T
    out["by coin"] = g.groupby("coin")["ex"].agg(["size", "mean"]).round(4)
    out["by year"] = g.groupby("yr")["ex"].agg(["size", "mean"]).round(4)
    # weekday on daily next-day return in RA, all days
    d = df[ra & df["fwd1"].notna()]
    wd = d.groupby("wd")["fwd1"].agg(["size", "mean", "std"])
    wd["t"] = (wd["mean"] - d["fwd1"].mean()) / (wd["std"] / np.sqrt(wd["size"]))
    out["weekday next-day RA"] = wd.round(5)
    return out
