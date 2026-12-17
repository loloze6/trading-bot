def explore(data):
    import numpy as np, pandas as pd
    out = {}
    recs = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            if n < 800:
                continue
            c = b["close"].astype(float).values
            v = pd.Series(b["volume"].astype(float).values)
            ret24 = pd.Series(c).pct_change(24)
            absm = ret24.abs().rolling(720, min_periods=300).mean()
            vr = v.rolling(24).mean() / v.shift(24).rolling(720, min_periods=300).mean()
            ts = pd.to_datetime(b["timestamp"])
            fc = b["forecast"].astype(float).values
            for H in (24, 48, 96, 168):
                for i in range(0, n - H, H):
                    recs.append(dict(H=H, coin=coin, w=w, fwd=c[i + H] / c[i] - 1, fc=fc[i],
                                     sz=ret24.iloc[i] / absm.iloc[i] if absm.iloc[i] else np.nan,
                                     vr=vr.iloc[i], tr=b["regime_trend"].iloc[i],
                                     ag=b["regime_agitation"].iloc[i], day=ts.iloc[i].floor("D"),
                                     yr=ts.iloc[i].year))
    df = pd.DataFrame(recs)
    df["ex"] = df["fwd"] - df.groupby(["H", "coin"])["fwd"].transform("mean")

    def summ(g):
        ds = g.groupby("day")["ex"].sum()
        t = g["ex"].mean() / (ds.std(ddof=1) * np.sqrt(len(ds)) / len(g)) if len(ds) > 2 else np.nan
        return pd.Series({"n": len(g), "days": len(ds), "mean_ex%": 100 * g["ex"].mean(),
                          "mean_fwd%": 100 * g["fwd"].mean(), "t_day": t})

    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 30:
            return pd.Series({"n": len(g), "slope": np.nan, "t_day": np.nan})
        xc = g[x] - g[x].mean()
        b1 = (xc * g["ex"]).sum() / (xc ** 2).sum()
        e = g["ex"] - g["ex"].mean() - b1 * xc
        s = (xc * e).groupby(g["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (xc ** 2).sum()
        return pd.Series({"n": len(g), "slope": b1, "t_day": b1 / se})

    f = df[df["fc"] > 0].copy()
    f["fq"] = f.groupby("H")["fc"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["falls: top quintile by horizon"] = f[f["fq"] == 4].groupby("H").apply(summ)
    out["falls: slope on fc by horizon x agitation"] = f.groupby(["H", "ag"]).apply(lambda g: slope(g, "fc"))
    out["falls: slope on fc by horizon x trend"] = f.groupby(["H", "tr"]).apply(lambda g: slope(g, "fc"))
    f48 = f[f["H"] == 48]
    out["H48 top quintile by agitation"] = f48[f48["fq"] == 4].groupby("ag").apply(summ)
    out["H48 top quintile by year"] = f48[f48["fq"] == 4].groupby("yr").apply(summ)
    out["H48 top quintile by coin"] = f48[f48["fq"] == 4].groupby("coin").apply(summ)
    # rising calm: falls continue? graded by size
    a = df[(df["H"] == 48)].dropna(subset=["sz"]).copy()
    rc = a[(a["tr"] == "rising") & (a["ag"] == "calm")]
    out["rising calm H48 slope ex on sz (all bars)"] = slope(rc, "sz")
    rcf = rc[rc["sz"] < 0]
    out["rising calm falls by sz tercile"] = rcf.groupby(pd.qcut(rcf["sz"], 3, labels=False)).apply(summ)
    out["rising calm falls by year"] = rcf.groupby("yr").apply(summ)
    # agitated any trend: falls graded by size x volume
    ag = a[(a["ag"] == "agitated") & (a["sz"] < 0)].copy()
    ag["prod"] = -ag["sz"] * ag["vr"]
    out["agitated falls slope on size*vol"] = slope(ag, "prod")
    out["agitated falls slope on size only"] = slope(ag.assign(m=-ag["sz"]), "m")
    out["agitated falls by prod tercile"] = ag.groupby(pd.qcut(ag["prod"], 3, labels=False)).apply(summ)
    return out
