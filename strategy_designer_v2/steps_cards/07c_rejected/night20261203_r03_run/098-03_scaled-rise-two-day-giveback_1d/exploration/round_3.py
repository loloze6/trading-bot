def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            mabs = r1.abs().rolling(30, min_periods=20).mean()
            b["sr"] = r1 / mabs
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["cl"] = (b["close"] - b["low"]) / rng
            b["uw"] = (b["high"] - np.maximum(b["open"], b["close"])) / b["close"] / mabs
            b["f2"] = c.shift(-2) / c - 1
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b[["coin","win","pos","year","day","sr","cl","uw","f2","rc"]])
    d = pd.concat(rows)
    g = d[d["pos"] % 2 == 0]
    drift = g.groupby("coin")["f2"].mean()
    d["x2"] = d["f2"] - d["coin"].map(drift)
    rc = d[d["rc"] & (d["pos"] % 2 == 0)].dropna(subset=["cl","x2","sr"]).copy()
    def summ(df, by):
        t = df.groupby(by)["x2"].agg(["count","mean","std"])
        t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"]))
        return t.round(4)
    def slope_t(df, xcol, ycol="x2"):
        df = df.dropna(subset=[xcol, ycol])
        if len(df) < 10: return np.nan, np.nan, len(df), 0
        x = df[xcol] - df[xcol].mean(); y = df[ycol]
        b = (x*y).sum() / (x*x).sum()
        e = y - y.mean() - b*x
        s = (x*e).groupby(df["day"]).sum(); G = len(s)
        se = np.sqrt((s**2).sum() * G/(G-1)) / (x*x).sum()
        return b, b/se, len(df), G
    out = {}
    rc["clq"] = pd.qcut(rc["cl"].rank(method="first"), 5, labels=False)
    out["x2 by close-location quintile (all rc days)"] = summ(rc, "clq")
    out["cl ranges"] = rc.groupby("clq")["cl"].agg(["min","max"]).round(2)
    up = rc[rc["sr"] > 0].copy()
    up["clq"] = pd.qcut(up["cl"].rank(method="first"), 4, labels=False)
    out["up days x2 by cl quartile"] = summ(up, "clq")
    res = []
    for nm, df in [("all", rc), ("up days", up), ("cl>=0.5", rc[rc["cl"] >= 0.5]), ("up & cl>=0.5", up[up["cl"] >= 0.5])]:
        b, t, n, G = slope_t(df, "cl"); res.append({"set": nm, "x": "cl", "slope": b, "t": t, "n": n, "days": G})
        b, t, n, G = slope_t(df, "sr"); res.append({"set": nm, "x": "sr", "slope": b, "t": t, "n": n, "days": G})
    out["slopes in subsets"] = pd.DataFrame(res).round(5)
    rc["hi"] = rc["cl"] >= rc["cl"].quantile(0.8)
    out["top-cl quintile x2 by coin"] = summ(rc[rc["hi"]], "coin")
    out["top-cl quintile x2 by year"] = summ(rc[rc["hi"]], "year")
    res = []
    for yv, df in rc.groupby("year"):
        b, t, n, G = slope_t(df, "cl"); res.append({"year": yv, "slope": b, "t": t, "n": n})
    out["cl slope by year"] = pd.DataFrame(res).round(4)
    res = []
    for cv, df in rc.groupby("coin"):
        b, t, n, G = slope_t(df, "cl"); res.append({"coin": cv, "slope": b, "t": t, "n": n})
    out["cl slope by coin"] = pd.DataFrame(res).round(4)
    rc["prod"] = rc["sr"].clip(lower=0) * rc["cl"]
    b, t, n, G = slope_t(rc, "prod")
    out["stretch slope (sr+ x cl)"] = f"slope {b:.5f} t {t:.2f} n {n} days {G}"
    out["corr cl uw"] = float(rc["cl"].corr(rc["uw"]))
    return out
