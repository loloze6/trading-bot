def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            b["fwd"] = c.shift(-H) / c - 1
            b["r1"] = c.pct_change()
            b["r5"] = c / c.shift(5) - 1
            b["r10"] = c / c.shift(10) - 1
            b["r20"] = c / c.shift(20) - 1
            b["vr"] = v / v.shift(1).rolling(30).mean()
            b["vr5"] = v.rolling(5).mean() / v.shift(5).rolling(30).mean()
            rng = (b["high"] - b["low"]).astype(float)
            b["clpos"] = (c - b["low"]) / rng.replace(0, np.nan)
            b["hi20"] = c / b["high"].rolling(20).max() - 1
            b["vol20"] = b["r1"].rolling(20).std()
            b["vol60"] = b["r1"].rolling(60).std()
            b["vratio"] = b["vol20"] / b["vol60"]
            b["ma20d"] = c / c.rolling(20).mean() - 1
            b["upw"] = (b["r1"] > 0).astype(float).rolling(10).sum()
            b["wick"] = (b["high"] - np.maximum(b["open"], c)) / rng.replace(0, np.nan)
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["fc"] = b["forecast"]
            b["pos"] = b["postRebalance_current_allocation"]
            b["coin"] = coin; b["win"] = w
            g = b.iloc[::H]
            g = g[(g["regime_trend"] == "rising") & (g["regime_agitation"] == "calm")]
            rows.append(g)
    d = pd.concat(rows)
    d = d.dropna(subset=["fwd"])
    # coin drift: mean fwd over all grid bars of coin (all regimes)
    allg = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            f = (c.shift(-H) / c - 1).iloc[::H].dropna()
            allg.append(pd.DataFrame({"coin": coin, "f": f}))
    drift = pd.concat(allg).groupby("coin")["f"].mean()
    d["ex"] = d["fwd"] - d["coin"].map(drift)
    d["sx"] = -d["ex"]  # short side excess
    out = {"n_cases": len(d), "mean_short_excess_all": d["sx"].mean(),
           "t_all": stats.ttest_1samp(d["sx"], 0).statistic}
    def q(col, k=5):
        x = d.dropna(subset=[col])
        x = x.assign(b=pd.qcut(x[col].rank(method="first"), k, labels=False))
        r = x.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=("sx", "size"),
                               short_ex=("sx", "mean"), raw_fwd=("fwd", "mean"))
        r["t"] = x.groupby("b")["sx"].apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))))
        rho = stats.spearmanr(x[col], x["sx"])
        r.loc["rho", "short_ex"] = rho.correlation; r.loc["rho", "t"] = rho.pvalue
        return r
    for col in ["r1", "r5", "r10", "r20", "vr", "vr5", "clpos", "hi20", "vol20", "vratio", "ma20d", "upw", "wick"]:
        out["q_" + col] = q(col)
    out["weekday"] = d.groupby("wd")["sx"].agg(["size", "mean"])
    out["by_coin"] = d.groupby("coin")["sx"].agg(["size", "mean"])
    out["by_win"] = d.groupby("win")["sx"].agg(["size", "mean"])
    return out
