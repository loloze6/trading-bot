def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; o = b["open"]; hi = b["high"]; lo = b["low"]
            rng = hi - lo
            ar20 = rng.rolling(20, min_periods=20).mean()
            r1 = c.pct_change()
            vol20 = r1.rolling(20, min_periods=15).std()
            f = pd.DataFrame({"coin": coin, "win": w})
            f["lw"] = (np.minimum(o, c) - lo) / ar20
            f["uw"] = (hi - np.maximum(o, c)) / ar20
            f["clv"] = (c - lo) / rng.replace(0, np.nan)
            f["d1z"] = r1 / vol20
            f["r5z"] = (c / c.shift(5) - 1) / (vol20 * np.sqrt(5))
            f["r10z"] = (c / c.shift(10) - 1) / (vol20 * np.sqrt(10))
            f["r20z"] = (c / c.shift(20) - 1) / (vol20 * np.sqrt(20))
            f["rng_rel"] = rng / ar20
            hh = hi.rolling(20).max(); ll = lo.rolling(20).min()
            f["pos20"] = (c - ll) / (hh - ll)
            f["vol_ratio"] = r1.rolling(10).std() / r1.rolling(60, min_periods=40).std()
            f["volu_rel"] = b["volume"] / b["volume"].rolling(20).mean()
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.dayofweek
            f["fwd"] = c.shift(-H) / c - 1
            f["fwd1"] = c.shift(-1) / c - 1
            f["fwd5"] = c.shift(-5) / c - 1
            f["grid"] = (np.arange(len(b)) % H == 0)
            f["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            f["dayi"] = pd.to_datetime(b["timestamp"]).dt.floor("D").astype("int64")
            g = f[f["grid"]]["fwd"].dropna()
            allret.append(g)
            frames.append(f)
        drift = pd.concat(allret).mean()
        F = pd.concat(frames)
        F["ex"] = F["fwd"] - drift
        rows.append(F)
    D = pd.concat(rows, ignore_index=True)
    G = D[D["grid"] & D["cc"]].dropna(subset=["ex"])
    out = {"n_cc_grid": len(G), "mean_ex_cc": G["ex"].mean(),
           "t_ex_cc": stats.ttest_1samp(G["ex"], 0).statistic}
    def qtab(col, q=5):
        x = G.dropna(subset=[col]).copy()
        x["q"] = pd.qcut(x[col].rank(method="first"), q, labels=False)
        t = x.groupby("q").agg(lo=(col, "min"), hi=(col, "max"), n=("ex", "size"),
                               mean_ex=("ex", "mean"), sd=("ex", "std"))
        t["t"] = t["mean_ex"] / (t["sd"] / np.sqrt(t["n"]))
        rho = stats.spearmanr(x[col], x["ex"])
        t.loc["spearman"] = [rho.correlation, rho.pvalue, len(x), np.nan, np.nan, np.nan]
        return t.round(4)
    for col in ["lw", "uw", "clv", "d1z", "r5z", "r10z", "r20z", "rng_rel", "pos20", "vol_ratio", "volu_rel"]:
        out["q_" + col] = qtab(col)
    wd = G.groupby("wd")["ex"].agg(["size", "mean", "std"])
    wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["size"]))
    out["weekday"] = wd.round(4)
    cw = G.groupby("coin")["ex"].agg(["size", "mean"])
    out["by_coin"] = cw.round(4)
    # book: days in regime
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bk.append(d.assign(coin=coin, win=w))
    out["n_days_rows"] = sum(len(x) for x in bk)
    return out
