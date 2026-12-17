def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            r24 = c / c.shift(24) - 1
            r72 = c / c.shift(72) - 1
            r4 = c / c.shift(4) - 1
            s24 = r24.abs().rolling(720, min_periods=200).mean()
            s72 = r72.abs().rolling(720, min_periods=200).mean()
            s4 = r4.abs().rolling(720, min_periods=200).mean()
            v = b["volume"].astype(float)
            vrel = v.rolling(24).sum() / v.rolling(720, min_periods=200).mean() / 24
            df = pd.DataFrame({"coin": coin, "win": w, "year": ts.dt.year, "hour": ts.dt.hour,
                               "z24": r24 / s24, "z72": r72 / s72, "z4": r4 / s4,
                               "vrel": vrel,
                               "f24": c.shift(-24) / c - 1, "f48": c.shift(-48) / c - 1,
                               "f72": c.shift(-72) / c - 1, "f4": c.shift(-4) / c - 1,
                               "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                               "i": np.arange(len(b))})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for h in ["f4", "f24", "f48", "f72"]:
        d[h + "x"] = d[h] - d.groupby("coin")[h].transform("mean")
    def summ(g, col, by):
        a = g.groupby(by)[col].agg(["count", "mean", "std"])
        a["t"] = a["mean"] / (a["std"] / np.sqrt(a["count"]))
        a["mean_bps"] = a["mean"] * 1e4
        return a[["count", "mean_bps", "t"]].round(2)
    out = {}
    # 24h grid, any hour offset: use positions i%24==k for robustness -> use all offsets but per-offset grids pooled? keep i%24==0
    g = d[d.i % 24 == 0].dropna(subset=["z24", "f24x"]).copy()
    bins = [-np.inf, -3, -2.5, -2, -1.5, -1, 0, 1, 2, np.inf]
    g["zb"] = pd.cut(g.z24, bins)
    out["f24x by 24h fall z bins"] = summ(g, "f24x", "zb")
    g2 = g.dropna(subset=["f72x"])
    out["f72x by 24h z bins"] = summ(g2, "f72x", "zb")
    # 72h falls over 72h grid
    g3 = d[d.i % 72 == 0].dropna(subset=["z72", "f72x"]).copy()
    g3["zb"] = pd.cut(g3.z72, [-np.inf, -2.5, -2, -1.5, -1, 0, 1, 2, np.inf])
    out["f72x by 72h z bins (72h grid)"] = summ(g3, "f72x", "zb")
    # deep 24h falls: by agitation, by year, by window sign
    deep = g[g.z24 < -1.5].copy()
    out["deep24 fall f24x by agitation"] = summ(deep, "f24x", "agit")
    out["deep24 fall f24x by trend"] = summ(deep, "f24x", "trend")
    out["deep24 fall f24x by year"] = summ(deep, "f24x", "year")
    out["deep24 fall f24x by coin"] = summ(deep, "f24x", "coin")
    # graded inside deep falls with volume
    deep["vq"] = pd.qcut(deep.vrel, 3, labels=False, duplicates="drop")
    out["deep24 fall f24x by 24h volume tercile"] = summ(deep, "f24x", "vq")
    # regression slope of f24x on min(z24,0) on all grid
    x = np.minimum(g.z24, 0); y = g.f24x
    b1 = np.cov(x, y)[0, 1] / x.var()
    res = y - y.mean() - b1 * (x - x.mean())
    se = np.sqrt((res**2).sum() / (len(x) - 2) / ((x - x.mean())**2).sum())
    out["slope f24x on fall z24 (neg z only)"] = pd.Series({"slope_bps": b1*1e4, "t": b1/se, "n": len(x)}).round(2)
    # same for rises: f24x on max(z24,0)
    x = np.maximum(g.z24, 0)
    b1 = np.cov(x, y)[0, 1] / x.var()
    res = y - y.mean() - b1 * (x - x.mean())
    se = np.sqrt((res**2).sum() / (len(x) - 2) / ((x - x.mean())**2).sum())
    out["slope f24x on rise z24"] = pd.Series({"slope_bps": b1*1e4, "t": b1/se, "n": len(x)}).round(2)
    # 4h deep falls by ending hour block, 24h horizon (4h grid)
    g4 = d[d.i % 4 == 0].dropna(subset=["z4", "f24x"]).copy()
    big = g4[g4.z4 < -2].copy(); big["hb"] = big.hour // 4
    out["4h z<-2 falls: f4x by end hour block"] = summ(big, "f4x", "hb")
    return out
