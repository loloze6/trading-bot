def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30).std()
            hi20 = c.rolling(20).max()
            b["slip"] = (c / hi20 - 1) / sd30
            b["ret5"] = (c / c.shift(5) - 1) / (sd30 * np.sqrt(5))
            b["ret20"] = (c / c.shift(20) - 1) / (sd30 * np.sqrt(20))
            b["r1z"] = r1 / sd30
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (c - b["low"]) / rng
            b["rngz"] = (rng / c) / sd30
            b["volz"] = np.log(b["volume"].replace(0, np.nan)) - np.log(b["volume"].replace(0, np.nan)).rolling(30).mean()
            b["vol_ratio"] = r1.rolling(10).std() / sd30
            b["f10"] = c.shift(-10) / c - 1
            b["f5"] = c.shift(-5) / c - 1
            b["f1"] = c.shift(-1) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows on grid
    g = df[df["pos"] % 10 == 0].dropna(subset=["f10"])
    drift = g.groupby("coin")["f10"].mean()
    df["x10"] = df["f10"] - df["coin"].map(drift)
    g = df[(df["pos"] % 10 == 0) & df["rc"]].dropna(subset=["x10"])
    out["n rc grid cases"] = len(g)
    out["rc grid x10 mean"] = g["x10"].mean()
    def corr_tab(gg, ycol="x10"):
        res = {}
        for f in ["slip", "ret5", "ret20", "r1z", "clv", "rngz", "volz", "vol_ratio"]:
            d = gg.dropna(subset=[f, ycol])
            if len(d) > 10:
                rho, p = stats.spearmanr(d[f], d[ycol])
                res[f] = {"n": len(d), "spearman": rho, "p": p}
        return pd.DataFrame(res).T
    out["rc grid: spearman feature vs x10"] = corr_tab(g)
    # all-bar (overlapping) as robustness
    gall = df[df["rc"]].dropna(subset=["x10"])
    out["rc all bars (overlap): spearman vs x10"] = corr_tab(gall)
    # quintile tables on grid
    for f in ["slip", "ret20", "clv", "volz", "vol_ratio", "rngz"]:
        d = g.dropna(subset=[f])
        q = pd.qcut(d[f], 5, labels=False, duplicates="drop")
        t = d.groupby(q)["x10"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        t["fmean"] = d.groupby(q)[f].mean()
        out[f"q5 {f} -> x10 (grid)"] = t
    # weekday on all rc bars next-day return
    d = df[df["rc"]].dropna(subset=["f1"])
    t = d.groupby("wd")["f1"].agg(["count", "mean", "std"]); t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"]))
    out["rc weekday next-day ret"] = t
    # by year book days
    t = g.groupby("yr")["x10"].agg(["count", "mean"])
    out["rc grid x10 by year"] = t
    return out
