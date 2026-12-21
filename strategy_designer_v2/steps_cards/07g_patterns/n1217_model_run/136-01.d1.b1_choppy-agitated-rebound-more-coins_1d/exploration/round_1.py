def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std()
            z = r / sd
            fwd2 = c.shift(-2) / c - 1
            fwd1 = c.shift(-1) / c - 1
            fwd5 = c.shift(-5) / c - 1
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            clv = (b["close"] - b["low"]) / rng
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "z": z, "r": r,
                               "fwd1": fwd1, "fwd2": fwd2, "fwd5": fwd5, "clv": clv,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "wd": ts.dt.weekday, "year": ts.dt.year,
                               "alloc": b["postRebalance_current_allocation"], "fc": b["forecast"]})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # coin drift over all windows, 2-bar grid
    g2 = d[d.pos % 2 == 0].copy()
    drift = g2.groupby("coin")["fwd2"].mean()
    g2["ex2"] = g2["fwd2"] - g2["coin"].map(drift)
    g2["reg"] = g2["trend"].astype(str) + "_" + g2["agit"].astype(str)
    g2["zb"] = pd.cut(g2["z"], [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf])
    out = {}
    def summ(x):
        x = x.dropna()
        n = len(x)
        return pd.Series({"n": n, "mean": x.mean(), "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    out["ex2 by z bin all"] = g2.groupby("zb")["ex2"].apply(summ).unstack()
    out["ex2 by regime x zbin"] = g2.groupby(["reg", "zb"])["ex2"].apply(summ).unstack().round(4)
    # slope of ex2 on z by regime
    sl = []
    for reg, gg in g2.dropna(subset=["z", "ex2"]).groupby("reg"):
        if len(gg) > 30:
            res = stats.linregress(gg["z"], gg["ex2"])
            sl.append((reg, len(gg), res.slope, res.slope / res.stderr))
    out["slope ex2 on z by regime"] = pd.DataFrame(sl, columns=["reg", "n", "slope", "t"])
    # close location for large falls in choppy
    ch = g2[(g2.trend == "choppy") & (g2.z < -1)].copy()
    ch["clvb"] = pd.cut(ch["clv"], [0, 0.33, 0.66, 1.0], include_lowest=True)
    out["choppy falls z<-1 by close loc"] = ch.groupby(["agit", "clvb"])["ex2"].apply(summ).unstack().round(4)
    # weekday in all regimes 1-day grid
    d1 = d.copy()
    dr1 = d1.groupby("coin")["fwd1"].mean()
    d1["ex1"] = d1["fwd1"] - d1["coin"].map(dr1)
    out["ex1 by weekday"] = d1.groupby("wd")["ex1"].apply(summ).unstack().round(4)
    d1["reg"] = d1["trend"].astype(str) + "_" + d1["agit"].astype(str)
    out["ex1 by regime"] = d1.groupby("reg")["ex1"].apply(summ).unstack().round(4)
    # 5-day after large up days by regime
    g5 = d[d.pos % 5 == 0].copy()
    dr5 = g5.groupby("coin")["fwd5"].mean()
    g5["ex5"] = g5["fwd5"] - g5["coin"].map(dr5)
    g5["reg"] = g5["trend"].astype(str) + "_" + g5["agit"].astype(str)
    g5["zb"] = pd.cut(g5["z"], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf])
    out["ex5 by regime x zbin"] = g5.groupby(["reg", "zb"])["ex5"].apply(summ).unstack().round(4)
    # book gains by year
    days = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            x = dd.copy(); x["coin"] = coin; x["win"] = w; days.append(x)
    dd = pd.concat(days)
    dd["year"] = pd.to_datetime(dd["day"]).dt.year
    out["book ret by window"] = dd.groupby("win")["book_return"].agg(["count", "mean"]).round(5)
    return out
