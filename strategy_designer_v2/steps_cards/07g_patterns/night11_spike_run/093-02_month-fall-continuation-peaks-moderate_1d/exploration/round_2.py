def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            depth = (c / c.shift(30) - 1) / (sd20 * np.sqrt(30))
            tr60 = c / c.shift(60) - 1
            sd30 = r1.rolling(30).std()
            ag = sd30 / sd30.rolling(120, min_periods=60).median()
            z5 = (c / c.shift(5) - 1) / (sd20 * np.sqrt(5))
            f3 = c.shift(-3) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            idx = np.arange(0, len(b), 3)
            rows.append(pd.DataFrame({"coin": coin, "win": w, "day": ts.dt.floor("D").iloc[idx].values,
                "depth": depth.iloc[idx].values, "tr60": tr60.iloc[idx].values, "ag": ag.iloc[idx].values,
                "z5": z5.iloc[idx].values, "f3": f3.iloc[idx].values,
                "alloc": b["postRebalance_current_allocation"].iloc[idx].values}))
    D = pd.concat(rows).dropna(subset=["f3", "depth"])
    D["drift"] = D.groupby("coin")["f3"].transform("mean")
    D["sd3"] = D.groupby("coin")["f3"].transform("std")
    D["ex"] = D["f3"] - D["drift"]
    D["st"] = D["ex"] / D["sd3"]
    def summ(g):
        if len(g) < 10: return pd.Series({"n": len(g)})
        dd = g.groupby("day")["st"].sum(); nd = len(dd)
        t = dd.sum() / (dd.std(ddof=1) * np.sqrt(nd))
        return pd.Series({"n": len(g), "days": nd, "mean_ex_%": 100*g["ex"].mean(),
                          "mean_tot_%": 100*g["f3"].mean(), "strength": g["st"].mean(), "t_day": t})
    def slope(g, col):
        g = g.dropna(subset=[col])
        x = g[col] - g[col].mean(); y = g["st"]
        b = (x*y).sum() / (x*x).sum()
        e = y - y.mean() - b*x
        s = (x*e).groupby(g["day"]).sum()
        se = np.sqrt((s**2).sum()) / (x*x).sum()
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "slope": b, "t_day": b/se})
    out = {}
    D["dbin"] = pd.cut(D["depth"], [-np.inf,-1.5,-1,-0.5,0,0.5,1,1.5,2,np.inf])
    out["by_depth_full"] = D.groupby("dbin", observed=True).apply(summ)
    out["slope_all"] = slope(D, "depth")
    out["slope_neg"] = slope(D[D.depth < 0], "depth")
    out["slope_pos"] = slope(D[D.depth >= 0], "depth")
    D["trend"] = np.where(D.tr60 > 0.10, "rising", np.where(D.tr60 < -0.10, "falling", "choppy"))
    D.loc[D.tr60.isna(), "trend"] = "na"
    D["agit"] = np.where(D.ag > 1, "agitated", "calm"); D.loc[D.ag.isna(), "agit"] = "na"
    out["slope_by_trend"] = D.groupby("trend").apply(lambda g: slope(g, "depth"))
    out["slope_by_agit"] = D.groupby("agit").apply(lambda g: slope(g, "depth"))
    out["slope_by_profile"] = D.groupby(["trend","agit"]).apply(lambda g: slope(g, "depth") if len(g) > 30 else pd.Series({"n": len(g)}))
    D["half"] = np.where(D.win.str[1:].astype(int) <= 12, "w1-w12", "w13-w18")
    out["slope_by_half"] = D.groupby("half").apply(lambda g: slope(g, "depth"))
    out["slope_by_coin"] = D.groupby("coin").apply(lambda g: slope(g, "depth"))
    out["depth_pos_by_trend"] = D[D.depth >= 0.5].groupby("trend").apply(summ)
    out["depth_neg_by_trend"] = D[D.depth <= -0.5].groupby("trend").apply(summ)
    out["slope_z5"] = slope(D, "z5")
    return out
