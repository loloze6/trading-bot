def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 10
    rows = []
    allret = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            b["fwd"] = c.shift(-H) / c - 1
            b["r20"] = c / c.shift(20) - 1
            b["r5"] = c / c.shift(5) - 1
            b["r1"] = r1
            b["sd30"] = r1.rolling(30, min_periods=20).std()
            b["s20"] = b["r20"] / (b["sd30"] * np.sqrt(20))
            b["s5"] = b["r5"] / (b["sd30"] * np.sqrt(5))
            b["s1"] = b["r1"] / b["sd30"]
            hi = b["high"].astype(float).rolling(20).max(); lo = b["low"].astype(float).rolling(20).min()
            b["pos20"] = (c - lo) / (hi - lo)
            rng = (b["high"] - b["low"]).astype(float)
            b["clv"] = (c - b["low"]) / rng.replace(0, np.nan)
            b["volz"] = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            b["volratio"] = b["sd30"] / r1.rolling(90, min_periods=60).std()
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            # run length in cc
            grp = (b["cc"] != b["cc"].shift()).cumsum()
            b["age"] = b.groupby(grp).cumcount()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            g = b.iloc[::H].dropna(subset=["fwd"])
            allret.append(g[["fwd"]].assign(coin=coin))
            g = g.assign(coin=coin, win=w)
            rows.append(g)
    G = pd.concat(rows)
    A = pd.concat(allret)
    drift = A.groupby("coin")["fwd"].mean()
    G["ex_short"] = -(G["fwd"] - G["coin"].map(drift))
    cc = G[G["cc"]].copy()
    out = {"n grid all": len(G), "n grid cc": len(cc),
           "drift": drift,
           "cc ex_short mean/t": pd.Series({"mean": cc["ex_short"].mean(), "t": stats.ttest_1samp(cc["ex_short"], 0).statistic})}
    def bins(col, q=4):
        d = cc.dropna(subset=[col]).copy()
        d["bin"] = pd.qcut(d[col], q, duplicates="drop")
        t = d.groupby("bin", observed=True)["ex_short"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        sp = stats.spearmanr(d[col], d["ex_short"])
        t.loc["spearman", "mean"] = sp.correlation; t.loc["spearman", "t"] = sp.pvalue
        return t
    for col in ["s20", "s5", "s1", "pos20", "clv", "volz", "volratio", "age", "forecast"]:
        out["bin " + col] = bins(col)
    for k in ["wd", "year", "coin"]:
        t = cc.groupby(k)["ex_short"].agg(["count", "mean"])
        out["by " + k] = t
    # book on regime days
    bd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w]
            d = d.copy()
            d["cc"] = ((bb["regime_trend"] == "choppy") & (bb["regime_agitation"] == "calm")).values[:len(d)] if len(bb) == len(d) else np.nan
            d["coin"] = coin; d["win"] = w
            bd.append(d)
    D = pd.concat(bd)
    out["book by coin"] = D.groupby("coin")["book_return"].agg(["count", "mean", "std"])
    out["book by year"] = D.assign(y=pd.to_datetime(D["day"]).dt.year).groupby("y")["book_return"].agg(["count", "mean", "sum"])
    return out
