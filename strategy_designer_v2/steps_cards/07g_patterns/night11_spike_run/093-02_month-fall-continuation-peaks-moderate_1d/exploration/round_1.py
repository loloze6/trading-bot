def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            depth = (c / c.shift(30) - 1) / (sd20 * np.sqrt(30))
            z1 = r1 / sd20
            r5 = c / c.shift(5) - 1
            z5 = r5 / (sd20 * np.sqrt(5))
            volrank = sd20 / sd20.rolling(60, min_periods=30).median()
            rng = (b["high"] - b["low"]) / c / sd20
            clpos = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            f3 = c.shift(-3) / c - 1
            f1 = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            idx = np.arange(0, len(b), 3)
            d = pd.DataFrame({"coin": coin, "win": w, "day": ts.dt.floor("D").iloc[idx].values,
                              "wd": ts.dt.weekday.iloc[idx].values, "yr": ts.dt.year.iloc[idx].values,
                              "depth": depth.iloc[idx].values, "z1": z1.iloc[idx].values, "z5": z5.iloc[idx].values,
                              "volrank": volrank.iloc[idx].values, "rng": rng.iloc[idx].values,
                              "clpos": clpos.iloc[idx].values, "f3": f3.iloc[idx].values,
                              "f1": f1.iloc[idx].values, "us3": (c.shift(-3)/c-1).iloc[idx].values,
                              "fc": b["forecast"].iloc[idx].values,
                              "alloc": b["postRebalance_current_allocation"].iloc[idx].values})
            rows.append(d)
    D = pd.concat(rows).dropna(subset=["f3"])
    D["drift"] = D.groupby("coin")["f3"].transform("mean")
    D["sd3"] = D.groupby("coin")["f3"].transform("std")
    D["ex"] = D["f3"] - D["drift"]
    D["st"] = D["ex"] / D["sd3"]
    def summ(g):
        g = g.dropna(subset=["ex"])
        if len(g) < 10: return pd.Series({"n": len(g)})
        dd = g.groupby("day")["st"].sum()
        nd = len(dd)
        t = dd.sum() / (dd.std(ddof=1) * np.sqrt(nd)) if nd > 1 else np.nan
        return pd.Series({"n": len(g), "days": nd, "mean_ex_%": 100*g["ex"].mean(),
                          "mean_tot_%": 100*g["f3"].mean(), "strength": g["st"].mean(), "t_day": t})
    out = {}
    out["overall_drift_by_coin"] = D.groupby("coin").agg(n=("f3","size"), drift_pct=("f3", lambda x: 100*x.mean()), sd3=("f3", lambda x: 100*x.std()))
    D["dbin"] = pd.cut(D["depth"], [-np.inf,-2,-1.5,-1,-0.5,0,0.5,1,1.5,2,np.inf])
    out["by_depth"] = D.groupby("dbin", observed=True).apply(summ)
    D["z1bin"] = pd.cut(D["z1"], [-np.inf,-2.5,-1.5,-0.5,0.5,1.5,2.5,np.inf])
    out["by_z1"] = D.groupby("z1bin", observed=True).apply(summ)
    D["z5bin"] = pd.cut(D["z5"], [-np.inf,-2,-1,0,1,2,np.inf])
    out["by_z5"] = D.groupby("z5bin", observed=True).apply(summ)
    D["vbin"] = pd.qcut(D["volrank"], 5)
    out["by_volrank"] = D.groupby("vbin", observed=True).apply(summ)
    out["by_weekday"] = D.groupby("wd").apply(summ)
    out["by_year"] = D.groupby("yr").apply(summ)
    D["rbin"] = pd.qcut(D["rng"], 5)
    out["by_range"] = D.groupby("rbin", observed=True).apply(summ)
    D["cbin"] = pd.cut(D["clpos"], [0,0.2,0.4,0.6,0.8,1.0], include_lowest=True)
    out["by_closepos"] = D.groupby("cbin", observed=True).apply(summ)
    D["inpos"] = np.where(D["alloc"] < -1e-6, "short", "flat")
    out["by_pos"] = D.groupby("inpos").apply(summ)
    # interaction: depth sign x z1 sign
    D["dneg"] = np.where(D["depth"] < 0, "depth<0", "depth>=0")
    D["z1s"] = pd.cut(D["z1"], [-np.inf,-1,1,np.inf], labels=["down","mid","up"])
    out["depth_x_z1"] = D.groupby(["dneg","z1s"], observed=True).apply(summ)
    return out
