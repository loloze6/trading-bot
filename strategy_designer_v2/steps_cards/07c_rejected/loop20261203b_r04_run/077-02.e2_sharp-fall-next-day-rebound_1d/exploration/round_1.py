def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=15).std()
            z = r1 / sd
            hi = c.rolling(20, min_periods=15).max()
            depth = (c / hi - 1) / sd
            ret5p = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "z": z, "depth": depth, "r5p": ret5p,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                               "year": pd.to_datetime(b["timestamp"]).dt.year.values,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D").astype("int64").values})
            for h in [1, 2, 3, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per horizon, non-overlapping grid
    drift = {}
    for h in [1, 2, 3, 5, 10]:
        g = d[d["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    fa = d[(d.trend == "falling") & (d.agit == "agitated")].copy()
    out["regime counts"] = d.groupby(["trend", "agit"]).size().unstack()
    res = []
    for h in [1, 2, 3, 5, 10]:
        g = fa[fa["pos"] % h == 0].copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        for var in ["z", "depth", "r5p"]:
            gg = g.dropna(subset=[var, "ex"])
            if var == "z":
                gg = gg[gg.z < 0]
            if len(gg) < 20: continue
            sl = stats.linregress(gg[var], gg["ex"])
            # day-clustered mean
            dm = gg.groupby("day")["ex"].sum()
            tmean = gg["ex"].mean() / (dm.std() * np.sqrt(len(dm)) / len(gg)) if len(dm) > 1 else np.nan
            res.append({"h": h, "var": var, "n": len(gg), "corr": gg[var].corr(gg["ex"]),
                        "slope_t": sl.slope / sl.stderr, "mean_ex%": 100 * gg["ex"].mean(), "t_mean": tmean})
    out["falling agitated: excess vs signal"] = pd.DataFrame(res)
    # quintile buckets of z (down days) and depth at h=1,3,5
    for h in [1, 3, 5]:
        g = fa[fa["pos"] % h == 0].copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        gz = g[g.z < 0].dropna(subset=["z", "ex"])
        gz["q"] = pd.qcut(gz["z"], 4, labels=["q1deep", "q2", "q3", "q4small"])
        out[f"z quartiles h{h}"] = gz.groupby("q")["ex"].agg(["count", "mean", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
        gd = g.dropna(subset=["depth", "ex"])
        gd["q"] = pd.qcut(gd["depth"], 4, labels=["q1deep", "q2", "q3", "q4shallow"])
        out[f"depth quartiles h{h}"] = gd.groupby("q")["ex"].agg(["count", "mean", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    # by coin, by year, h=1 and h=3, for z on down days
    for h in [1, 3]:
        g = fa[fa["pos"] % h == 0].copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        gz = g[g.z < 0].dropna(subset=["z", "ex"])
        out[f"by coin h{h} (down days)"] = gz.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "mean_ex%": 100*x.ex.mean(), "corr_z": x.z.corr(x.ex)}))
        out[f"by year h{h} (down days)"] = gz.groupby("year").apply(lambda x: pd.Series({"n": len(x), "mean_ex%": 100*x.ex.mean(), "corr_z": x.z.corr(x.ex)}))
    return out
