def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            dr = b["close"] / b["close"].shift(1) - 1
            b["z"] = dr / dr.rolling(20).std()
            b["z3"] = (b["close"] / b["close"].shift(3) - 1) / (dr.rolling(20).std() * np.sqrt(3))
            b["fc"] = b["forecast"]
            for h in [5, 7, 10]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos_idx"] = np.arange(len(b))
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    def clus_slope(g, x, y):
        g = g[[x, y, "timestamp"]].dropna()
        if len(g) < 5: return (np.nan, np.nan, len(g), 0)
        X = g[x] - g[x].mean(); b = (X * g[y]).sum() / (X ** 2).sum()
        e = g[y] - g[y].mean() - b * X
        s = (X * e).groupby(g["timestamp"]).sum()
        se = np.sqrt((s ** 2).sum()) / (X ** 2).sum()
        return (b, b / se, len(g), g["timestamp"].nunique())
    res = []; bycoin = []; byyear = []
    for h in [5, 7, 10]:
        g = df[(df["pos_idx"] % h == 0) & df["inreg"]].copy()
        drift = df[df["pos_idx"] % h == 0].groupby("coin")[f"f{h}"].mean()
        g["u"] = g[f"f{h}"] - g["coin"].map(drift)
        for nm, sub, x in [("z_all", g, "z"), ("z_up", g[g["z"] > 0], "z"), ("fc_all", g, "fc"), ("z3_all", g, "z3"), ("z3_up", g[g["z3"] > 0], "z3")]:
            b, t, n, nd = clus_slope(sub, x, "u")
            res.append({"h": h, "grp": nm, "slope_pct": b * 100, "t_day": t, "n": n, "days": nd})
        # z_up terciles
        up = g[(g["z"] > 0) & g["u"].notna()].copy()
        up["q"] = pd.qcut(up["z"], 3, labels=["low", "mid", "high"])
        for q, s in up.groupby("q"):
            res.append({"h": h, "grp": f"up_{q}", "slope_pct": s["u"].mean() * 100, "t_day": s["u"].mean() / (s["u"].std() / np.sqrt(len(s))), "n": len(s), "days": s["timestamp"].nunique()})
        if h == 5:
            for c, s in g.groupby("coin"):
                b, t, n, nd = clus_slope(s, "z", "u"); bycoin.append({"coin": c, "slope_pct": b * 100, "t": t, "n": n})
            for y, s in g.groupby("year"):
                b, t, n, nd = clus_slope(s, "z", "u"); byyear.append({"year": y, "slope_pct": b * 100, "t": t, "n": n})
            # leave one window out
            lo = []
            for w in g["win"].unique():
                b, t, n, nd = clus_slope(g[g["win"] != w], "z", "u"); lo.append(t)
            out["h5_loo_min_t"] = float(np.nanmin(lo))
    out["slopes"] = pd.DataFrame(res)
    out["h5_by_coin"] = pd.DataFrame(bycoin)
    out["h5_by_year"] = pd.DataFrame(byyear)
    return out
