def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "r1": r1,
                               "fwd1": c.shift(-1) / c - 1, "fwd3": c.shift(-3) / c - 1,
                               "fwd14": c.shift(-14) / c - 1,
                               "r28": c / c.shift(28) - 1,
                               "sd60": r1.rolling(60, min_periods=20).std(),
                               "tr": b["regime_trend"], "ag": b["regime_agitation"],
                               "day": ts.dt.floor("D"), "wd": ts.dt.weekday, "yr": ts.dt.year,
                               "alloc": b["postRebalance_current_allocation"]})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}

    def tday(g, col):
        d = g.groupby("day")[col].sum()
        n = g[col].notna().sum()
        m = g[col].mean()
        se = np.sqrt((d - g.groupby("day")[col].count() * m).pow(2).sum()) / n
        return pd.Series({"n": n, "days": len(d), "mean": m, "t_day": m / se if se > 0 else np.nan})

    # weekday: next-day return of the coin from the weekday's close, day-clustered
    d1 = A.groupby("coin")["fwd1"].mean()
    A["u1"] = A["fwd1"] - A["coin"].map(d1)
    W = A.dropna(subset=["u1"])
    out["weekday of close -> next day unusual, day-clustered"] = W.groupby("wd").apply(lambda g: tday(g, "u1"))
    W2 = W[W.wd.isin([3, 4])]
    out["Thu+Fri close -> next day, by year"] = W2.groupby("yr").apply(lambda g: tday(g, "u1"))
    out["Thu+Fri close -> next day, by agit"] = W2.groupby("ag").apply(lambda g: tday(g, "u1"))
    out["Thu+Fri close -> next day, by trend"] = W2.groupby("tr").apply(lambda g: tday(g, "u1"))

    # large one-day falls scaled by own vol, 3-day after, grid 3, agitated, graded
    H = A[A.pos % 3 == 0].dropna(subset=["fwd3", "r1", "sd60"]).copy()
    d3 = H.groupby("coin")["fwd3"].mean()
    H["u3"] = H.fwd3 - H.coin.map(d3)
    H["z"] = H.r1 / H.sd60
    H["zq"] = pd.cut(H.z, [-99, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, 99])
    out["z(own 60d vol) -> 3d unusual, agitated, day-clustered"] = H[H.ag == "agitated"].groupby("zq").apply(lambda g: tday(g, "u3"))
    out["z -> 3d unusual, agitated, by trend (z<-1.5)"] = H[(H.ag == "agitated") & (H.z < -1.5)].groupby("tr").apply(lambda g: tday(g, "u3"))

    # agitated vs calm 14-day unusual, grid 14, by window group
    G = A[A.pos % 14 == 0].dropna(subset=["fwd14"]).copy()
    d14 = G.groupby("coin")["fwd14"].mean()
    G["u14"] = G.fwd14 - G.coin.map(d14)
    out["14d unusual by agit, day-clustered"] = G.groupby("ag").apply(lambda g: tday(g, "u14"))
    out["14d unusual by agit x yr"] = G[G.ag != "unknown"].groupby(["yr", "ag"])["u14"].agg(["count", "mean"]).unstack()

    # book: the strategy's net exposure and next-day return by trend inside agitated
    B = A[(A.ag == "agitated") & (A.alloc.abs() > 0)].dropna(subset=["fwd1"]).copy()
    B["g"] = B.alloc * B.fwd1
    out["book gross gain per coin-day by trend (agitated, in position)"] = B.groupby("tr").apply(lambda g: tday(g, "g"))
    return out
