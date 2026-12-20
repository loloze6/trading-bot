def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd = r.rolling(60, min_periods=30).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "z": r / sd, "sd": sd,
                "n1": c.shift(-1) / c - 1, "n3": c.shift(-3) / c - 1,
                "r5": c / c.shift(5) - 1,
                "rng": (b["high"] - b["low"]) / c,
                "pos": (c - b["low"]) / (b["high"] - b["low"]),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "alloc": b["postRebalance_current_allocation"],
                "volrel": b["volume"] / b["volume"].rolling(20, min_periods=10).mean(),
            })
            d["grid3"] = (np.arange(len(d)) % 3) == 0
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    mu1 = D.groupby("coin")["n1"].mean()
    D["x1"] = D["n1"] - D["coin"].map(mu1)
    mu3 = D[D.grid3].groupby("coin")["n3"].mean()
    D["x3"] = D["n3"] - D["coin"].map(mu3)
    D["day"] = D["ts"].dt.floor("D")
    D["reg"] = D["trend"].astype(str) + "_" + D["agit"].astype(str)
    D["zb"] = pd.cut(D["z"], [-99, -2, -1, -0.3, 0.3, 1, 2, 99])

    def tday(s, col):
        s = s.dropna(subset=[col])
        g = s.groupby("day")[col].mean()
        n = len(g)
        if n < 5:
            return pd.Series({"n": len(s), "days": n, "mean%": np.nan, "t": np.nan})
        return pd.Series({"n": len(s), "days": n, "mean%": 100 * g.mean(),
                          "t": g.mean() / (g.std() / np.sqrt(n))})

    out = {}
    out["by_zbucket_all"] = D.groupby("zb").apply(lambda s: tday(s, "x1")).round(3)
    ch = D[D.trend == "choppy"]
    out["choppy_by_zbucket"] = ch.groupby("zb").apply(lambda s: tday(s, "x1")).round(3)
    out["reg_x_sign_1d"] = D.assign(sg=np.sign(D.r)).groupby(["reg", "sg"]).apply(lambda s: tday(s, "x1")).round(3)
    G = D[D.grid3]
    out["reg_x_zb_3d_grid"] = G[G.z.abs() > 1].assign(sg=np.sign(G.z)).groupby(["reg", "sg"]).apply(lambda s: tday(s, "x3")).round(3)
    out["weekday_all"] = D.groupby(D.ts.dt.dayofweek).apply(lambda s: tday(s, "x1")).round(3)
    out["choppy_down_by_closepos"] = ch[ch.r < 0].groupby(pd.qcut(ch[ch.r < 0]["pos"], 4, duplicates="drop")).apply(lambda s: tday(s, "x1")).round(3)
    out["choppy_down_by_volrel"] = ch[ch.r < 0].groupby(pd.qcut(ch[ch.r < 0]["volrel"], 4, duplicates="drop")).apply(lambda s: tday(s, "x1")).round(3)
    out["r5_quint_all_3d"] = G.groupby(pd.qcut(G["r5"] / (G["sd"] * np.sqrt(5)), 5)).apply(lambda s: tday(s, "x3")).round(3)
    out["r5_quint_choppy_3d"] = G[G.trend == "choppy"].groupby(pd.qcut(G[G.trend == "choppy"]["r5"] / (G[G.trend == "choppy"]["sd"] * np.sqrt(5)), 5)).apply(lambda s: tday(s, "x3")).round(3)
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            dd.append(t.assign(coin=coin, win=w))
    DD = pd.concat(dd, ignore_index=True)
    bk = DD.groupby("day")["book_return"].mean().dropna()
    out["book_by_win"] = DD.groupby("win")["book_return"].agg(["mean", "std", "count"]).assign(mean_bps=lambda x: x["mean"] * 1e4).round(5)
    return out
