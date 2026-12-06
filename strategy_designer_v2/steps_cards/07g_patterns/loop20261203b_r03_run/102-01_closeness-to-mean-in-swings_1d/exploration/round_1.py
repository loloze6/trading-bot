def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        grid_all = []
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            b["fwd5"] = c.shift(-5) / c - 1
            b["r1"] = c.pct_change()
            b["r5"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            b["vol30"] = b["r1"].rolling(30).std()
            b["r5z"] = b["r5"] / (b["vol30"] * np.sqrt(5))
            b["r20z"] = b["r20"] / (b["vol30"] * np.sqrt(20))
            rng = (b["high"] - b["low"]).astype(float)
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["rangez"] = (rng / c) / b["vol30"]
            b["hi20"] = c / b["high"].rolling(20).max() - 1
            b["hi20z"] = b["hi20"] / b["vol30"]
            b["volr"] = b["volume"] / b["volume"].rolling(20).mean()
            b["vratio"] = b["r1"].rolling(10).std() / b["vol30"]
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["win"] = w
            b["pos"] = np.arange(len(b))
            g = b[b["pos"] % 5 == 0]
            grid_all.append(g["fwd5"])
            frames.append(g)
        drift = pd.concat(grid_all).dropna().mean()
        for g in frames:
            g = g.copy()
            g["ex"] = g["fwd5"] - drift
            g["coin"] = coin
            rows.append(g)
    d = pd.concat(rows)
    d = d[(d["regime_trend"] == "rising") & (d["regime_agitation"] == "agitated")].dropna(subset=["ex"])
    out["n cases, mean ex, t"] = pd.Series({"n": len(d), "mean_ex": d["ex"].mean(),
                                            "t": stats.ttest_1samp(d["ex"], 0).statistic})
    feats = ["r1", "r5", "r20", "r5z", "r20z", "clv", "rangez", "hi20z", "volr", "vratio"]
    res = []
    for f in feats:
        x = d[[f, "ex"]].dropna()
        q = pd.qcut(x[f].rank(method="first"), 3, labels=[0, 1, 2])
        lo, hi = x["ex"][q == 0], x["ex"][q == 2]
        rho, p = stats.spearmanr(x[f], x["ex"])
        res.append({"feat": f, "n": len(x), "lo": lo.mean(), "mid": x["ex"][q == 1].mean(),
                    "hi": hi.mean(), "t_hi_lo": stats.ttest_ind(hi, lo, equal_var=False).statistic,
                    "rho": rho, "p": p})
    out["terciles"] = pd.DataFrame(res).round(4)
    out["by coin"] = d.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    out["by window"] = d.groupby("win")["ex"].agg(["count", "mean"]).round(4)
    out["by weekday"] = d.groupby("wd")["ex"].agg(["count", "mean"]).round(4)
    # daily book
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["win"] = w; dd.append(x)
    dd = pd.concat(dd)
    dd["wd"] = pd.to_datetime(dd["day"]).dt.weekday
    out["book by weekday"] = dd.groupby("wd")[["book_return", "coin_return"]].mean().mul(1e4).round(2)
    return out
