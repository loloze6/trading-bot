def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            fr = b["funding_rate"].astype(float)
            gap = fr - fr.shift(1).rolling(90, min_periods=30).mean()
            z = (gap - gap.rolling(90, min_periods=22).mean()) / gap.rolling(90, min_periods=22).std()
            c = b["close"].astype(float)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "z": z.values,
                              "fc": b["forecast"].values, "trend": b["regime_trend"].values,
                              "agit": b["regime_agitation"].values,
                              "year": pd.to_datetime(b["timestamp"]).dt.year.values,
                              "r5past": (c / c.shift(5) - 1).values})
            for h in [1, 3, 5, 10, 20]:
                d[f"f{h}"] = (c.shift(-h) / c - 1).values
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    def grid(h):
        g = D[(D["pos"] % h == 0)].dropna(subset=[f"f{h}", "z"]).copy()
        g["ex"] = g[f"f{h}"] - g.groupby("coin")[f"f{h}"].transform("mean")
        return g
    res = []
    for h in [1, 3, 5, 10, 20]:
        g = grid(h)
        g["q"] = pd.qcut(g["z"], 5, labels=False)
        for q, s in g.groupby("q"):
            res.append({"h": h, "z_quint": q, "n": len(s), "z_mean": s["z"].mean(), "ex_mean%": 100*s["ex"].mean(),
                        "t": s["ex"].mean() / (s["ex"].std() / np.sqrt(len(s)))})
        sl = stats.linregress(g["z"], g["ex"])
        res.append({"h": h, "z_quint": "slope", "n": len(g), "z_mean": np.nan, "ex_mean%": 100*sl.slope, "t": sl.slope/sl.stderr})
    out["by_z_quintile_and_horizon"] = pd.DataFrame(res)
    g = grid(5)
    def slope_t(s):
        if len(s) < 20: return pd.Series({"n": len(s), "slope%": np.nan, "t": np.nan})
        sl = stats.linregress(s["z"], s["ex"]); return pd.Series({"n": len(s), "slope%": 100*sl.slope, "t": sl.slope/sl.stderr,
                 "ex_hiZ%": 100*s.loc[s.z > 1, "ex"].mean(), "ex_loZ%": 100*s.loc[s.z < -1, "ex"].mean()})
    out["h5_by_coin"] = g.groupby("coin").apply(slope_t)
    out["h5_by_trend"] = g.groupby("trend").apply(slope_t)
    out["h5_by_agit"] = g.groupby("agit").apply(slope_t)
    out["h5_by_window"] = g.groupby("win").apply(slope_t)
    g["pastsign"] = np.where(g["r5past"] > 0, "past_up", "past_down")
    out["h5_by_past5d"] = g.groupby("pastsign").apply(slope_t)
    out["funding_desc"] = D["z"].describe()
    return out
