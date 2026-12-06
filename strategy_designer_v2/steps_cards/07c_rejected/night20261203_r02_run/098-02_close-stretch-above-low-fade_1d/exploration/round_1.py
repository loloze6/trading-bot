def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean daily return over all windows
        allr = []
        for w, b in wins.items():
            allr.append(b["close"].pct_change().dropna())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"])
            b["clv"] = ((b["close"] - b["low"]) / rng.replace(0, np.nan))
            b["mrng"] = rng.shift(1).rolling(30, min_periods=20).mean()
            b["stretch"] = (b["close"] - b["low"]) / b["mrng"]
            b["rngrel"] = rng / b["mrng"]
            b["ret1"] = b["close"].pct_change()
            b["ret5p"] = b["close"] / b["close"].shift(5) - 1
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"]
            n = len(b)
            for h in [1, 2, 3, 5]:
                fwd = b["close"].shift(-h) / b["close"] - 1
                grid = np.arange(0, n, h)
                sub = b.iloc[grid].copy()
                sub["fwd"] = fwd.iloc[grid].values
                sub["ex"] = sub["fwd"] - ((1 + mu) ** h - 1)
                sub["h"] = h; sub["coin"] = coin; sub["win"] = w
                sub["year"] = pd.to_datetime(sub["timestamp"]).dt.year
                rows.append(sub[sub["inreg"]][["coin", "win", "year", "h", "clv", "stretch", "rngrel", "ret1", "ret5p", "fwd", "ex", "pos", "timestamp"]])
    d = pd.concat(rows).dropna(subset=["fwd", "clv", "stretch"])
    out = {}
    def tt(x):
        x = x.dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    d["clvq"] = pd.qcut(d["clv"], 5, labels=False, duplicates="drop")
    d["strq"] = pd.qcut(d["stretch"], 5, labels=False, duplicates="drop")
    d["r1q"] = pd.qcut(d["ret1"], 5, labels=False, duplicates="drop")
    d["rngq"] = pd.qcut(d["rngrel"], 5, labels=False, duplicates="drop")
    d["r5q"] = pd.qcut(d["ret5p"], 5, labels=False, duplicates="drop")
    for col in ["clvq", "strq", "r1q", "rngq", "r5q"]:
        out["excess by " + col + " x h"] = d.groupby(["h", col])["ex"].apply(tt).unstack().reset_index().pivot(index=col, columns="h", values=["mean%", "t"]).round(3)
    d1 = d[d.h == 1]
    out["h1 counts n"] = len(d1)
    out["h1 slope ex~clv by coin"] = d1.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "slope": stats.linregress(g["clv"], g["ex"]).slope, "t": stats.linregress(g["clv"], g["ex"]).slope / stats.linregress(g["clv"], g["ex"]).stderr, "meanex%": 100 * g["ex"].mean()})).round(4)
    out["h1 slope ex~clv by year"] = d1.groupby("year").apply(lambda g: pd.Series({"n": len(g), "slope": stats.linregress(g["clv"], g["ex"]).slope, "t": stats.linregress(g["clv"], g["ex"]).slope / stats.linregress(g["clv"], g["ex"]).stderr, "meanex%": 100 * g["ex"].mean()})).round(4)
    out["h1 mean ex by clvq x up/down day"] = d1.assign(up=d1["ret1"] > 0).groupby(["up", "clvq"])["ex"].apply(tt).unstack().round(3)
    out["h1 mean ex by clvq x rngq(hi/lo)"] = d1.assign(wide=d1["rngq"] >= 3).groupby(["wide", "clvq"])["ex"].apply(tt).unstack().round(3)
    out["overall mean ex by h"] = d.groupby("h")["ex"].apply(tt).unstack().round(3)
    return out
