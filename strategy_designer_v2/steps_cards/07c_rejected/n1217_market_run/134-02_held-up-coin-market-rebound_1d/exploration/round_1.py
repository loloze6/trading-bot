def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            m = b["market_return"].astype(float)
            d = pd.DataFrame({"ts": pd.to_datetime(b["timestamp"]).dt.strftime("%Y-%m-%d"),
                              "coin": coin, "win": w, "pos": np.arange(len(b))})
            d["r0"] = c / c.shift(1) - 1
            d["mkt"] = m
            d["mstd"] = m / m.abs().shift(1).rolling(30, min_periods=20).mean()
            for h in (1, 2, 3, 5):
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["trend"] = b["regime_trend"].values
            d["agit"] = b["regime_agitation"].values
            d["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = {h: D.groupby("coin")[f"f{h}"].apply(lambda s: s.iloc[::1].mean()) for h in (1, 2, 3, 5)}
    for h in (1, 2, 3, 5):
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(drift[h])
    D["rel"] = D["r0"] - D["mkt"]

    def tday(sub, h):
        s = sub.dropna(subset=[f"x{h}"])
        g = s.groupby("ts")[f"x{h}"].sum()
        n = len(g)
        if n < 5:
            return pd.Series({"cases": len(s), "days": n, "mean%": np.nan, "t": np.nan})
        return pd.Series({"cases": len(s), "days": n, "mean%": 100 * s[f"x{h}"].mean(),
                          "t": g.mean() / (g.std(ddof=1) / np.sqrt(n))})

    out = {}
    mf = D[D["mkt"] < 0]
    # horizons, non-overlapping grid per window
    res = {}
    for h in (1, 2, 3, 5):
        g = D[D["pos"] % h == 0]
        g = g[g["mkt"] < 0]
        res[f"heldup h{h}"] = tday(g[g["rel"] >= 0], h)
        res[f"fellmore h{h}"] = tday(g[g["rel"] < 0], h)
        res[f"allfall h{h}"] = tday(g, h)
        gu = D[(D["pos"] % h == 0) & (D["mkt"] >= 0)]
        res[f"mktup h{h}"] = tday(gu, h)
    out["by horizon and group"] = pd.DataFrame(res).T
    # size of market fall buckets (all coin-days)
    D["mq"] = pd.cut(D["mstd"], [-99, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 99])
    out["h1 by market move std (all coins)"] = D.groupby("mq").apply(lambda s: tday(s, 1))
    out["h3 by market move std grid"] = D[D["pos"] % 3 == 0].groupby("mq").apply(lambda s: tday(s, 3))
    # held up vs fell more by depth
    mf = mf.copy()
    mf["grp"] = np.where(mf["rel"] >= 0, "heldup", "fellmore")
    mf["dq"] = pd.cut(mf["mstd"], [-99, -2, -1, -0.5, 0])
    out["h1 by depth x group"] = mf.groupby(["dq", "grp"]).apply(lambda s: tday(s, 1))
    # coin's own move bucket on market down days
    mf["oq"] = pd.qcut(mf["r0"], 5, labels=False)
    out["h1 by coin own move quintile, mkt down"] = mf.groupby("oq").apply(lambda s: tday(s, 1))
    out["h1 heldup by regime"] = mf[mf.grp == "heldup"].groupby(["trend", "agit"]).apply(lambda s: tday(s, 1))
    out["h1 all mktfall by regime"] = mf.groupby(["trend", "agit"]).apply(lambda s: tday(s, 1))
    out["h1 heldup by coin"] = mf[mf.grp == "heldup"].groupby("coin").apply(lambda s: tday(s, 1))
    out["h1 heldup by year"] = mf[mf.grp == "heldup"].groupby("year").apply(lambda s: tday(s, 1))
    # slope of next day on mstd among market down days
    s = mf.dropna(subset=["x1", "mstd"])
    out["slope x1 on mstd mktdown"] = pd.Series(stats.linregress(s["mstd"], s["x1"])._asdict())
    return out
