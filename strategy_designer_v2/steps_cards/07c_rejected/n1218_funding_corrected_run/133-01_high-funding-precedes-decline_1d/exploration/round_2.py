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
            lvl = (fr - fr.shift(1).rolling(90, min_periods=30).mean()) / fr.shift(1).rolling(90, min_periods=30).std()
            c = b["close"].astype(float)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "z": z.values, "lvl": lvl.values,
                              "fr": fr.values, "trend": b["regime_trend"].values,
                              "agit": b["regime_agitation"].values,
                              "r5past": (c / c.shift(5) - 1).values,
                              "r20past": (c / c.shift(20) - 1).values,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values})
            for h in [3, 5, 10]:
                d[f"f{h}"] = (c.shift(-h) / c - 1).values
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    def grid(h, col="z"):
        g = D[(D["pos"] % h == 0)].dropna(subset=[f"f{h}", col]).copy()
        g["ex"] = g[f"f{h}"] - g.groupby("coin")[f"f{h}"].transform("mean")
        return g
    def clt(g, x):
        X = g[x] - g[x].mean(); e = g["ex"] - g["ex"].mean()
        b = (X * e).sum() / (X**2).sum()
        r = e - b * X
        s = (X * r).groupby(g["day"]).sum()
        G = len(s); var = (s**2).sum() / (X**2).sum()**2 * G / (G - 1)
        return b, b / np.sqrt(var), G
    res = []
    for h in [3, 5, 10]:
        for col in ["z", "lvl", "fr"]:
            g = grid(h, col)
            b, t, G = clt(g, col)
            hi = g.loc[g[col] > g[col].quantile(0.8), "ex"]; lo = g.loc[g[col] < g[col].quantile(0.2), "ex"]
            wt = stats.ttest_ind(hi, lo, equal_var=False)
            res.append({"h": h, "var": col, "n": len(g), "days": G, "slope": b, "t_day": t,
                        "hi20_ex%": 100*hi.mean(), "lo20_ex%": 100*lo.mean(), "hi_minus_lo_t": wt.statistic})
    out["slopes_clustered"] = pd.DataFrame(res)
    g = grid(5)
    g["side"] = np.where(g["z"] > 0, "above_usual", "below_usual")
    out["h5_side"] = g.groupby("side").apply(lambda s: pd.Series({"n": len(s), "ex%": 100*s.ex.mean(),
        "t": s.ex.mean()/(s.ex.std()/np.sqrt(len(s))), "tot%": 100*s["f5"].mean()}))
    # control for past momentum: residualise z on past returns
    g2 = g.dropna(subset=["r5past", "r20past"]).copy()
    out["corr_z_past"] = pd.Series({"corr_z_r5past": g2["z"].corr(g2["r5past"]), "corr_z_r20past": g2["z"].corr(g2["r20past"])})
    rows2 = []
    for tr in ["rising", "falling", "choppy"]:
        s = g[g.trend == tr]
        if len(s) > 30:
            b, t, G = clt(s, "z"); rows2.append({"trend": tr, "n": len(s), "slope": b, "t_day": t})
    out["h5_trend_clustered"] = pd.DataFrame(rows2)
    g["pq"] = pd.qcut(g["r5past"], 3, labels=["past_down", "past_mid", "past_up"])
    out["h5_by_past_tercile"] = g.groupby("pq").apply(lambda s: pd.Series({"n": len(s), "slope": clt(s, "z")[0], "t_day": clt(s, "z")[1]}))
    return out
