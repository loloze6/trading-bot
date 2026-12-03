def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            allr.append(b["close"].pct_change().dropna())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"])
            b["clv"] = ((b["close"] - b["low"]) / rng.replace(0, np.nan))
            b["mrng"] = rng.shift(1).rolling(30, min_periods=20).mean()
            b["rngrel"] = rng / b["mrng"]
            b["stretch"] = (b["close"] - b["low"]) / b["mrng"]
            b["hiexc"] = (2 * b["clv"] - 1) * b["rngrel"]   # signed location x relative width
            b["ret1"] = b["close"].pct_change()
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            n = len(b)
            for h in [1, 2, 3]:
                fwd = b["close"].shift(-h) / b["close"] - 1
                grid = np.arange(0, n, h)
                sub = b.iloc[grid].copy()
                sub["fwd"] = fwd.iloc[grid].values
                sub["ex"] = sub["fwd"] - ((1 + mu) ** h - 1)
                sub["h"] = h; sub["coin"] = coin; sub["win"] = w
                sub["year"] = pd.to_datetime(sub["timestamp"]).dt.year
                rows.append(sub[sub["inreg"]][["coin", "win", "year", "h", "day", "clv", "rngrel", "stretch", "hiexc", "ret1", "fwd", "ex"]])
    d = pd.concat(rows).dropna(subset=["fwd", "clv", "rngrel"])
    out = {}
    def clslope(g, x):
        g = g.dropna(subset=[x, "ex"])
        X = g[x] - g[x].mean(); y = g["ex"] - g["ex"].mean()
        b = (X * y).sum() / (X ** 2).sum()
        e = y - b * X
        sc = (X * e).groupby(g["day"]).sum()
        G = len(sc)
        se = np.sqrt((sc ** 2).sum() * G / max(G - 1, 1)) / (X ** 2).sum()
        return pd.Series({"n": len(g), "days": G, "slope": b, "t": b / se})
    res = []
    for h in [1, 2, 3]:
        for x in ["clv", "stretch", "hiexc", "rngrel"]:
            s = clslope(d[d.h == h], x); s["h"] = h; s["x"] = x; res.append(s)
    out["clustered slopes"] = pd.DataFrame(res).set_index(["h", "x"]).round(4)
    # clv deciles at h2 and h1 with day-clustered t of mean
    def cm(g):
        s = g.groupby("day")["ex"].sum(); 
        return pd.Series({"n": len(g), "mean%": 100 * g["ex"].mean(), "t_day": s.mean() / (s.std() / np.sqrt(len(s))) * 1})
    for h in [1, 2, 3]:
        dh = d[d.h == h].copy()
        dh["clvb"] = pd.cut(dh["clv"], [0, .2, .4, .6, .8, .9, 1.0001], include_lowest=True)
        out[f"h{h} by clv bin"] = dh.groupby("clvb").apply(cm).round(3)
    # top clv (>0.8) at h2 by coin and by year, and split by width
    d2 = d[(d.h == 2) & (d.clv > 0.8)]
    out["h2 clv>0.8 by coin"] = d2.groupby("coin").apply(cm).round(3)
    out["h2 clv>0.8 by year"] = d2.groupby("year").apply(cm).round(3)
    d2b = d[(d.h == 2)].copy()
    d2b["wq"] = pd.qcut(d2b["rngrel"], 3, labels=["narrow", "mid", "wide"])
    d2b["top"] = d2b["clv"] > 0.8
    out["h2 top-close x width"] = d2b.groupby(["top", "wq"]).apply(cm).round(3)
    return out
