def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            r1 = c.pct_change()
            b["r1"] = r1
            b["ret10"] = c / c.shift(10) - 1
            down = (r1 < 0).astype(float)
            b["dvs"] = (v * down).rolling(10).sum() / v.rolling(10).sum()
            b["dvs5"] = (v * down).rolling(5).sum() / v.rolling(5).sum()
            b["dfrac"] = down.rolling(10).mean()
            b["dvs_ex"] = b["dvs"] - b["dfrac"]
            b["vol20"] = r1.rolling(20).std()
            b["vol90"] = r1.rolling(90).std()
            b["volr"] = b["vol20"] / b["vol90"]
            b["r1z"] = r1 / b["vol20"]
            b["r3z"] = (c / c.shift(3) - 1) / (b["vol20"] * np.sqrt(3))
            for h in (1, 2, 3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["wn"] = int(str(w).lstrip("w"))
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 3, 5, 10):
        g = df[df["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = -(df[f"f{h}"] - df["coin"].map(drift))
    rc = df[df["rc"]].copy()
    out = {}
    def dayt(s, days):
        d = s.groupby(days).sum()
        n = len(d)
        return d.mean() / (d.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
    def slope(feat, h, sub=None, label=None):
        g = rc if sub is None else sub
        g = g[g["pos"] % h == 0].dropna(subset=[feat, f"x{h}"])
        if len(g) < 15: return {"n": len(g)}
        z = (g[feat] - g[feat].mean()) / g[feat].std()
        prod = z * g[f"x{h}"]
        rho, p = stats.spearmanr(g[feat], g[f"x{h}"])
        return {"n": len(g), "days": g["day"].nunique(), "rho": rho, "p": p,
                "cov%": 100 * prod.mean(), "t_day": dayt(prod, g["day"])}
    # features x horizons, with half split (early windows <=w12 vs later)
    res = {}
    for feat in ["dvs", "dvs5", "dfrac", "dvs_ex", "vol20", "volr", "r1z", "r3z"]:
        for h in (1, 2, 3, 5, 10):
            res[(feat, h, "all")] = slope(feat, h)
            res[(feat, h, "w<=12")] = slope(feat, h, rc[rc["wn"] <= 12])
            res[(feat, h, "w>12")] = slope(feat, h, rc[rc["wn"] > 12])
    T = pd.DataFrame(res).T
    out["slopes A (dvs family)"] = T.loc[["dvs", "dvs5", "dfrac", "dvs_ex"]][["n", "days", "rho", "p", "cov%", "t_day"]]
    out["slopes B (vol, z)"] = T.loc[["vol20", "volr", "r1z", "r3z"]][["n", "days", "rho", "p", "cov%", "t_day"]]
    # same but only ret10>0 (tested situation)
    up = rc[rc["ret10"] > 0]
    res2 = {}
    for feat in ["dvs", "dvs5", "vol20", "r1z"]:
        for h in (1, 3, 5):
            res2[(feat, h)] = slope(feat, h, up)
    out["ret10>0 slopes"] = pd.DataFrame(res2).T[["n", "days", "rho", "p", "cov%", "t_day"]]
    # vol20 by coin, h3
    res3 = {}
    for coin, g in rc.groupby("coin"):
        res3[coin] = slope("vol20", 3, g)
    out["vol20 h3 by coin"] = pd.DataFrame(res3).T
    res4 = {}
    for coin, g in rc.groupby("coin"):
        res4[coin] = slope("dvs", 3, g)
    out["dvs h3 by coin"] = pd.DataFrame(res4).T
    # correlation between features
    out["feature corr (spearman)"] = rc[["dvs", "dvs5", "dfrac", "vol20", "volr", "r1z", "r3z", "ret10"]].corr(method="spearman").round(2)
    # weekday x1 by half
    wdr = {}
    for half, g in [("w<=12", rc[rc["wn"] <= 12]), ("w>12", rc[rc["wn"] > 12])]:
        for wd, s in g.dropna(subset=["x1"]).groupby("wd"):
            wdr[(half, wd)] = {"n": len(s), "mean%": 100 * s["x1"].mean(), "t_day": dayt(s["x1"], s["day"])}
    out["weekday x1 by half"] = pd.DataFrame(wdr).T
    # vol20 quintile h5 grid, day t
    g = rc[rc["pos"] % 5 == 0].dropna(subset=["vol20", "x5"]).copy()
    g["q"] = pd.qcut(g["vol20"].groupby(g["coin"]).rank(pct=True), 5, labels=False, duplicates="drop")
    out["vol20 within-coin quintile h5"] = g.groupby("q").apply(lambda s: pd.Series({"n": len(s), "mean%": 100 * s["x5"].mean(), "t_day": dayt(s["x5"], s["day"])}))
    return out
