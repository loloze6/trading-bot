def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        # drift: mean 5-bar return on grid over all windows
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                allr.append(c[i + H] / c[i] - 1)
        drift = np.mean(allr) if allr else np.nan
        sd = np.std(allr, ddof=1) if len(allr) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]; h = b["high"]; l = b["low"]; o = b["open"]
            r1 = c.pct_change()
            vr = v / v.shift(1).rolling(30).mean()
            vol20 = r1.rolling(20).std()
            r10 = c / c.shift(10) - 1
            r20 = c / c.shift(20) - 1
            hi20 = c / h.rolling(20).max() - 1
            clv = (c - l) / (h - l).replace(0, np.nan)
            rng = (h - l) / c / vol20
            ma20 = c / c.rolling(20).mean() - 1
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "r1": r1, "r1z": r1 / vol20, "vr": vr, "r10z": r10 / (vol20 * np.sqrt(10)),
                               "r20z": r20 / (vol20 * np.sqrt(20)), "hi20": hi20, "clv": clv, "rng": rng,
                               "ma20": ma20 / vol20, "vol20": vol20,
                               "ex": -(fwd - drift), "exs": -(fwd - drift) / sd, "fwd1": -fwd1,
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                               "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                               "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"]})
            rows.append(df)
    D = pd.concat(rows)
    D = D[D["rc"] & D["ex"].notna()]
    G = D[D["pos"] % H == 0]
    out = {"n rising calm grid": len(G), "mean ex all rc grid": G["ex"].mean(),
           "t all": stats.ttest_1samp(G["ex"], 0).statistic}
    def q(col, sub, k=5):
        s = sub.dropna(subset=[col])
        s = s.assign(qq=pd.qcut(s[col], k, labels=False, duplicates="drop"))
        g = s.groupby("qq").agg(lo=(col, "min"), hi=(col, "max"), n=("ex", "size"),
                                ex=("ex", "mean"), exs=("exs", "mean"),
                                t=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
        rho = stats.spearmanr(s[col], s["ex"])
        g.loc["rho"] = [rho.correlation, rho.pvalue, len(s), np.nan, np.nan, np.nan]
        return g
    for col in ["vr", "r1z", "r10z", "r20z", "hi20", "clv", "rng", "ma20", "vol20"]:
        out["all rc: " + col] = q(col, G)
    up = G[G["r1"] > 0]
    out["up days: vr"] = q("vr", up)
    out["up days: r1z"] = q("r1z", up)
    out["by weekday"] = G.groupby("wd")["ex"].agg(["size", "mean"])
    out["by coin"] = G.groupby("coin")["ex"].agg(["size", "mean"])
    out["by window"] = G.groupby("win")["ex"].agg(["size", "mean"])
    return out
