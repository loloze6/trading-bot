def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=15).std()
            z = r1 / sd
            ret20 = c / c.shift(20) - 1
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(df), h)
                sub = pd.DataFrame({"coin": coin, "win": w, "h": h, "z": z.values[idx],
                                    "ret20": ret20.values[idx], "fwd": fwd.values[idx],
                                    "ag": df["regime_agitation"].values[idx],
                                    "tr": df["regime_trend"].values[idx],
                                    "year": pd.to_datetime(df["timestamp"]).dt.year.values[idx]})
                rows.append(sub)
    D = pd.concat(rows)
    D = D.dropna(subset=["fwd"])
    D["drift"] = D.groupby(["coin", "h"])["fwd"].transform("mean")
    D["ex"] = D["fwd"] - D["drift"]
    D = D.dropna(subset=["z", "ret20"])
    def summ(g):
        n = len(g)
        m = g["ex"].mean()
        t = m / (g["ex"].std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"n": n, "mean_ex_%": 100 * m, "t": t})
    D["zbin"] = pd.cut(D["z"], [-99, -2, -1, 0, 1, 2, 99])
    D["up20"] = np.where(D["ret20"] > 0, "up20", "dn20")
    ag = D[D["ag"] == "agitated"]
    out["agitated: by h, 20d sign, z bin"] = ag.groupby(["h", "up20", "zbin"], observed=True).apply(summ).round(3)
    # slope of ex on z for rises in up20 agitated, per h
    res = []
    for (h, reg), g in D[(D["z"] > 0) & (D["ret20"] > 0)].groupby(["h", "ag"]):
        if len(g) > 10:
            s = stats.linregress(g["z"], g["ex"])
            res.append({"h": h, "ag": reg, "n": len(g), "slope_%": 100 * s.slope, "t": s.slope / s.stderr})
    out["slope ex on z, rises in up20, by agitation"] = pd.DataFrame(res).round(3)
    res = []
    for (h, reg), g in D[(D["z"] > 0) & (D["ret20"] > 0)].groupby(["h", "tr"]):
        if len(g) > 10:
            s = stats.linregress(g["z"], g["ex"])
            res.append({"h": h, "tr": reg, "n": len(g), "slope_%": 100 * s.slope, "t": s.slope / s.stderr})
    out["slope ex on z, rises up20, by trend"] = pd.DataFrame(res).round(3)
    g5 = ag[(ag["h"] == 5) & (ag["z"] > 0) & (ag["ret20"] > 0)]
    out["h5 agitated up20 rises z>1.5 vs <=1.5 by coin"] = g5.assign(big=g5["z"] > 1.5).groupby(["coin", "big"]).apply(summ).round(3)
    out["h5 agitated up20 rises by year, big"] = g5.assign(big=g5["z"] > 1.5).groupby(["year", "big"]).apply(summ).round(3)
    return out
