def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        g_all = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std().shift(1)
            z = r / sd
            fwd2 = c.shift(-2) / c - 1
            fwd5 = c.shift(-5) / c - 1
            rng = (b["high"] - b["low"]).astype(float)
            clv = (c - b["low"]) / rng.replace(0, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "z": z, "r": r,
                               "fwd2": fwd2, "fwd5": fwd5, "clv": clv,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "day": ts.dt.floor("D"), "wd": ts.dt.weekday,
                               "pos_alloc": b["postRebalance_current_allocation"]})
            g_all.append(df)
        d = pd.concat(g_all)
        grid = d[d["pos"] % 2 == 0]
        d["drift2"] = grid["fwd2"].mean()
        d["sd2"] = grid["fwd2"].std()
        rows.append(d)
    D = pd.concat(rows)
    D["ex2"] = D["fwd2"] - D["drift2"]
    G = D[(D["pos"] % 2 == 0) & D["fwd2"].notna() & D["z"].notna()].copy()
    G["reg"] = G["trend"].astype(str) + " " + G["agit"].astype(str)

    def summ(sub):
        if len(sub) < 5:
            return pd.Series({"n": len(sub), "days": 0, "mean_ex2": np.nan, "t": np.nan})
        s = sub.groupby("day")["ex2"].sum()
        n = len(sub); D_ = len(s)
        m = sub["ex2"].mean()
        se = np.sqrt((s**2).sum() * D_ / (D_ - 1)) / n
        return pd.Series({"n": n, "days": D_, "mean_ex2": m, "t": m / se})

    out = {}
    falls = G[G["z"] < 0].copy()
    falls["zb"] = pd.cut(-falls["z"], [0, 0.5, 1, 1.5, 2, 3, 99])
    out["falls by regime x size"] = falls.groupby(["reg", "zb"]).apply(summ).reset_index()
    out["falls z>1.5 by trend"] = falls[falls["z"] < -1.5].groupby("trend").apply(summ)
    out["falls z>1.5 by agit"] = falls[falls["z"] < -1.5].groupby("agit").apply(summ)
    rises = G[G["z"] > 0].copy()
    rises["zb"] = pd.cut(rises["z"], [0, 1, 2, 99])
    out["rises by trend x size"] = rises.groupby(["trend", "zb"]).apply(summ).reset_index()
    big = falls[falls["z"] < -1.5].copy()
    big["clvb"] = pd.cut(big["clv"], [-0.01, 0.33, 0.66, 1.01])
    out["big falls by close loc (all regimes)"] = big.groupby("clvb").apply(summ)
    out["all bars by weekday"] = G.groupby("wd").apply(summ)
    # book
    br = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            x = dd[["day", "book_return", "coin_return"]].copy(); x["coin"] = coin; br.append(x)
    B = pd.concat(br).dropna()
    bd = B.groupby("day")[["book_return", "coin_return"]].mean()
    bd = bd[bd["book_return"] != 0]
    bd["wd"] = pd.to_datetime(bd.index).weekday
    out["book active days by weekday"] = bd.groupby("wd")["book_return"].agg(["count", "mean", "std"])
    return out
