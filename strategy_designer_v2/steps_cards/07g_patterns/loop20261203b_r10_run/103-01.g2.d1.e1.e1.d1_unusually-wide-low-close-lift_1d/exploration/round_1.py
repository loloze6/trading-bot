def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = (h - l)
            b["rr"] = rng / rng.rolling(20).mean()
            b["clv"] = (c - l) / rng.replace(0, np.nan)
            b["r1"] = c.pct_change()
            b["r5"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            b["vol20"] = b["r1"].rolling(20).std()
            b["volrat"] = b["volume"] / b["volume"].rolling(20).mean()
            b["dist_hi20"] = c / h.rolling(20).max() - 1
            b["f2"] = c.shift(-2) / c - 1
            b["f5"] = c.shift(-5) / c - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["fc"] = b["forecast"]
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["coin"] = coin; b["win"] = w
            b["grid2"] = (np.arange(len(b)) % 2 == 0)
            b["grid5"] = (np.arange(len(b)) % 5 == 0)
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["daykey"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    # normal drift per coin over all windows, on grid
    g2 = d[d.grid2 & d.f2.notna()]
    drift2 = g2.groupby("coin")["f2"].mean()
    g5 = d[d.grid5 & d.f5.notna()]
    drift5 = g5.groupby("coin")["f5"].mean()
    d["x2"] = d["f2"] - d["coin"].map(drift2)
    d["x5"] = d["f5"] - d["coin"].map(drift5)
    out = {}
    out["regime share by coin"] = d.groupby("coin")["inreg"].agg(["mean", "sum"])
    R2 = d[d.inreg & d.grid2 & d.x2.notna()].copy()
    R5 = d[d.inreg & d.grid5 & d.x5.notna()].copy()
    def tab(df, col, x, q=5):
        df = df[df[col].notna()].copy()
        df["b"] = pd.qcut(df[col].rank(method="first"), q, labels=False)
        t = df.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=(x, "size"),
                                mean=(x, "mean"), sd=(x, "std"))
        t["t"] = t["mean"] / (t["sd"] / np.sqrt(t["n"]))
        return t.drop(columns="sd")
    for col in ["rr", "clv", "r1", "r5", "r20", "vol20", "volrat", "dist_hi20", "fc"]:
        out[f"x2 by {col}"] = tab(R2, col, "x2")
    for col in ["rr", "r5", "r20", "dist_hi20"]:
        out[f"x5 by {col}"] = tab(R5, col, "x5")
    out["x2 by weekday"] = R2.groupby("wd")["x2"].agg(["size", "mean"])
    out["x2 by year"] = R2.groupby("yr")["x2"].agg(["size", "mean"])
    out["x2 by coin"] = R2.groupby("coin")["x2"].agg(["size", "mean"])
    # spearman of several vars vs x2
    sp = {}
    for col in ["rr", "clv", "r1", "r5", "r20", "vol20", "volrat", "dist_hi20", "fc"]:
        s = R2[[col, "x2"]].dropna()
        r, p = stats.spearmanr(s[col], s["x2"])
        sp[col] = (r, p, len(s))
    out["spearman x2"] = pd.DataFrame(sp, index=["rho", "p", "n"]).T
    sp = {}
    for col in ["rr", "clv", "r1", "r5", "r20", "dist_hi20"]:
        s = R5[[col, "x5"]].dropna()
        r, p = stats.spearmanr(s[col], s["x5"])
        sp[col] = (r, p, len(s))
    out["spearman x5"] = pd.DataFrame(sp, index=["rho", "p", "n"]).T
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; t["win"] = w; dd.append(t)
    D = pd.concat(dd, ignore_index=True)
    out["book days by window"] = D.groupby("win")["book_return"].agg(["size", "mean", "std"])
    return out
