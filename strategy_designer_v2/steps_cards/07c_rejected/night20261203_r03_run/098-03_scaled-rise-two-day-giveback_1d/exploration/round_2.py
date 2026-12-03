def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            mabs = r1.abs().rolling(30, min_periods=20).mean()
            b["sr"] = r1 / mabs
            b["sr3"] = (c / c.shift(3) - 1) / mabs
            b["sr5"] = (c / c.shift(5) - 1) / mabs
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["cl"] = (b["close"] - b["low"]) / rng
            b["uw"] = (b["high"] - np.maximum(b["open"], b["close"])) / b["close"] / mabs
            b["stretch"] = b["sr"].clip(lower=0) * b["cl"]
            b["d20"] = (c / c.rolling(20).max() - 1) / mabs
            for h in (1, 2, 3, 5):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["coin"] = coin; b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b[["coin","pos","year","day","sr","sr3","sr5","cl","uw","stretch","d20","f1","f2","f3","f5","rc"]])
    d = pd.concat(rows)
    drift = {}
    for h in (1,2,3,5):
        g = d[d["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(drift[h])
    rc = d[d["rc"]]
    def slope_t(df, xcol, ycol):
        df = df.dropna(subset=[xcol, ycol])
        x = df[xcol] - df[xcol].mean(); y = df[ycol]
        b = (x*y).sum() / (x*x).sum()
        e = y - y.mean() - b*x
        s = (x*e).groupby(df["day"]).sum()
        G = len(s)
        se = np.sqrt((s**2).sum() * G/(G-1)) / (x*x).sum()
        return b, b/se, len(df), G
    out = {}
    res = []
    for xcol in ["sr","sr3","sr5","cl","uw","stretch","d20"]:
        for h in (1,2,3,5):
            g = rc[rc["pos"] % h == 0]
            b, t, n, G = slope_t(g, xcol, f"x{h}")
            res.append({"x": xcol, "h": h, "slope": b, "t": t, "n": n, "days": G})
    out["slopes on rc grid (x vs excess return)"] = pd.DataFrame(res).round(5)
    g2 = rc[rc["pos"] % 2 == 0].dropna(subset=["sr3","x2"]).copy()
    g2["q"] = pd.qcut(g2["sr3"], 5, labels=False)
    t = g2.groupby("q")["x2"].agg(["count","mean","std"]); t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"]))
    out["x2 by 3-day scaled return quintile"] = t.round(4)
    out["sr3 quintile ranges"] = g2.groupby("q")["sr3"].agg(["min","max"]).round(2)
    g2 = rc[rc["pos"] % 2 == 0].dropna(subset=["d20","x2"]).copy()
    g2["q"] = pd.qcut(g2["d20"].rank(method="first"), 5, labels=False)
    t = g2.groupby("q")["x2"].agg(["count","mean","std"]); t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"]))
    out["x2 by distance to 20d high quintile (4=at high)"] = t.round(4)
    g2 = rc[rc["pos"] % 2 == 0].dropna(subset=["uw","x2"]).copy()
    g2["q"] = pd.qcut(g2["uw"].rank(method="first"), 5, labels=False)
    t = g2.groupby("q")["x2"].agg(["count","mean","std"]); t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"]))
    out["x2 by upper-wick quintile"] = t.round(4)
    out["rc raw mean f1,f2,f5"] = rc[["f1","f2","f5"]].mean().round(4)
    return out
