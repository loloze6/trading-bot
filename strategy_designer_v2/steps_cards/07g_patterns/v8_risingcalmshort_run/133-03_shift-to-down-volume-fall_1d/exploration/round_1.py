def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            n = len(b)
            b["pos"] = np.arange(n)
            b["r1p"] = c / c.shift(1) - 1
            b["r5p"] = c / c.shift(5) - 1
            b["r10p"] = c / c.shift(10) - 1
            b["r20p"] = c / c.shift(20) - 1
            b["f1"] = c.shift(-1) / c - 1
            b["f2"] = c.shift(-2) / c - 1
            b["f5"] = c.shift(-5) / c - 1
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (c - b["low"]) / rng
            b["vrel"] = v / v.rolling(20).mean()
            b["vol20"] = b["r1p"].rolling(20).std()
            b["rng_rel"] = (rng / c) / ((rng / c).rolling(20).mean())
            b["hi20"] = c / c.rolling(20).max() - 1
            b["ma20d"] = c / c.rolling(20).mean() - 1
            b["upstreak"] = 0
            s = 0; ups = []
            for x in b["r1p"].values:
                s = s + 1 if (x > 0) else 0
                ups.append(s)
            b["upstreak"] = ups
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # drift per coin (2-bar grid all windows)
    drift2 = B[B["pos"] % 2 == 0].groupby("coin")["f2"].mean()
    drift5 = B[B["pos"] % 5 == 0].groupby("coin")["f5"].mean()
    B["x2"] = B["f2"] - B["coin"].map(drift2)
    B["x5"] = B["f5"] - B["coin"].map(drift5)
    R = B[B["rc"]]
    out["rc bars per coin"] = R.groupby("coin").size()
    G2 = R[R["pos"] % 2 == 0].dropna(subset=["x2"])
    G5 = R[R["pos"] % 5 == 0].dropna(subset=["x5"])
    def tday(df, col):
        d = df.groupby("day")[col].sum()
        m = df[col].mean()
        dev = (df[col] - m).groupby(df["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(df)
        return m, m / se if se > 0 else np.nan, len(df)
    res = []
    for feat in ["r1p", "r5p", "r10p", "r20p", "clv", "vrel", "vol20", "rng_rel", "hi20", "ma20d", "upstreak", "forecast"]:
        for G, col in [(G2, "x2"), (G5, "x5")]:
            g = G.dropna(subset=[feat])
            try:
                q = pd.qcut(g[feat].rank(method="first"), 5, labels=False)
            except Exception:
                continue
            for k in range(5):
                gg = g[q == k]
                m, t, nn = tday(gg, col)
                res.append({"feat": feat, "h": col, "q": k, "mean%": round(100 * m, 3), "t": round(t, 2), "n": nn})
    res = pd.DataFrame(res)
    piv = res.pivot_table(index=["feat", "h"], columns="q", values="t")
    out["t of excess move by quintile (q0 low)"] = piv.round(2)
    out["mean% by quintile"] = res.pivot_table(index=["feat", "h"], columns="q", values="mean%").round(2)
    out["rc 2d excess by weekday"] = G2.groupby("wd")["x2"].agg(["mean", "count"]).round(4)
    out["rc 1d return by weekday (all rc bars)"] = R.groupby("wd")["f1"].agg(["mean", "count", lambda s: s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["rc 2d excess by coin"] = G2.groupby("coin")["x2"].agg(["mean", "count"]).round(4)
    out["rc 2d excess by window"] = G2.groupby("win")["x2"].agg(["mean", "count"]).round(4)
    return out
