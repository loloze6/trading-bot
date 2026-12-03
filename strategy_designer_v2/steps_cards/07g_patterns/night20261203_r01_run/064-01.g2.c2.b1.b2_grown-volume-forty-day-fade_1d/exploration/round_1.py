def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.copy().reset_index(drop=True)
            c = d["close"].astype(float); v = d["volume"].astype(float)
            d["r1"] = c.pct_change()
            d["r5"] = c / c.shift(5) - 1
            d["r20"] = c / c.shift(20) - 1
            d["vol20"] = d["r1"].rolling(20).std()
            d["vr"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            d["vr7"] = np.log(v.rolling(7).mean() / v.shift(7).rolling(30).mean())
            d["hi20"] = c / c.rolling(20).max() - 1
            d["rng"] = (d["high"] - d["low"]) / c
            d["clpos"] = (c - d["low"]) / (d["high"] - d["low"]).replace(0, np.nan)
            d["z5"] = d["r5"] / (d["vol20"] * np.sqrt(5))
            for h in (5, 10, 20):
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["pos"] = np.arange(len(d))
            d["coin"] = coin; d["win"] = w
            d["ra"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "agitated")
            d["wd"] = pd.to_datetime(d["timestamp"]).dt.weekday
            d["yr"] = pd.to_datetime(d["timestamp"]).dt.year
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    out["regime share"] = A.groupby(["regime_trend", "regime_agitation"]).size()
    out["RA bars by coin"] = A[A.ra].groupby("coin").size()
    feats = ["r5", "r20", "vr", "vr7", "hi20", "rng", "clpos", "z5", "vol20"]
    res = []
    for h in (5, 10, 20):
        drift = A[A.pos % h == 0].groupby("coin")[f"f{h}"].mean()
        G = A[(A.pos % h == 0) & A.ra].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift)
        G = G.dropna(subset=["ex"])
        t0 = stats.ttest_1samp(G["ex"], 0)
        res.append({"h": h, "feat": "ALL", "n": len(G), "mean_ex": G["ex"].mean(), "t": t0.statistic, "corr": np.nan, "q1": np.nan, "q5": np.nan})
        for f in feats:
            g = G.dropna(subset=[f])
            if len(g) < 20: continue
            r, p = stats.spearmanr(g[f], g["ex"])
            q = pd.qcut(g[f].rank(method="first"), 5, labels=False)
            m = g.groupby(q)["ex"].mean()
            res.append({"h": h, "feat": f, "n": len(g), "mean_ex": np.nan, "t": r * np.sqrt((len(g) - 2) / (1 - r * r)), "corr": r, "q1": m.iloc[0], "q5": m.iloc[-1]})
    out["RA features vs fwd excess"] = pd.DataFrame(res).round(4)
    # weekday in RA, daily
    D = A[A.ra].dropna(subset=["r1"])
    drift1 = A.groupby("coin")["r1"].mean()
    D = D.assign(ex=D["r1"] - D["coin"].map(drift1))
    out["RA next-day by weekday"] = D.assign(nx=D.groupby(["coin","win"])["r1"].shift(-1)).groupby("wd")["nx"].agg(["count","mean"]).round(4)
    out["RA by year 10d excess"] = A[(A.pos % 10 == 0) & A.ra].groupby("yr")["f10"].agg(["count","mean"]).round(4)
    # book: position vs fwd
    B = A[A.ra].copy()
    B["held"] = B["postRebalance_current_allocation"].astype(float)
    B["g"] = B["held"] * B.groupby(["coin","win"])["close"].transform(lambda s: s.shift(-1) / s - 1)
    out["book bar gain by held size quintile"] = B[B.held < 0].groupby(pd.qcut(B[B.held<0].held, 4, duplicates="drop"))["g"].agg(["count","mean"]).round(5)
    return out
