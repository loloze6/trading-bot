def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = [b["close"].astype(float).reset_index(drop=True).pct_change() for b in wins.values()]
        drift = pd.concat(allr).mean()
        sd1 = pd.concat(allr).std()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(20, min_periods=15).std()
            z = r / vol
            ts = pd.to_datetime(b["timestamp"])
            rng = (b["high"].astype(float) - b["low"].astype(float))
            clv = ((c - b["low"].astype(float)) / rng.replace(0, np.nan))
            df = pd.DataFrame({"coin": coin, "w": w, "z": z, "trend": b["regime_trend"],
                               "agit": b["regime_agitation"], "day": ts.dt.floor("D"),
                               "year": ts.dt.year, "clv": clv,
                               "f1": c.shift(-1) / c - 1 - drift, "sd1": sd1,
                               "r5": c / c.shift(5) - 1})
            df["f1s"] = df["f1"] / sd1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True).dropna(subset=["z", "f1"])

    def dayt(g, col="f1"):
        s = g.groupby("day")[col].sum()
        return pd.Series({"n": len(g), "days": s.size, "mean%": 100 * g[col].mean(),
                          "t": s.sum() / np.sqrt((s ** 2).sum())})

    def slope(g, xcol):
        g = g.dropna(subset=[xcol, "f1s"])
        x = g[xcol].values; y = g["f1s"].values
        xm = x - x.mean()
        b = (xm * y).sum() / (xm ** 2).sum()
        e = y - y.mean() - b * xm
        sc = pd.Series(xm * e).groupby(g["day"].values).sum()
        se = np.sqrt((sc ** 2).sum()) / (xm ** 2).sum()
        return pd.Series({"n": len(g), "slope": b, "t": b / se})

    out = {}
    # graded linear: down days, fall depth vs next day (scaled), by trend
    dn = D[D.z < 0].copy(); dn["x"] = -dn["z"].clip(lower=-4)
    out["down days: slope of next-day on fall depth, by trend"] = dn.groupby("trend").apply(lambda g: slope(g, "x")).round(3)
    out["down days: slope by trend x agitation"] = dn.groupby(["trend", "agit"]).apply(lambda g: slope(g, "x")).round(3)
    # up days: graded on rise, by trend
    up = D[D.z > 0].copy(); up["x"] = up["z"].clip(upper=4)
    out["up days: slope of next-day on rise size, by trend x agit"] = up.groupby(["trend", "agit"]).apply(lambda g: slope(g, "x")).round(3)
    # choppy calm small up days by year / coin
    cc = D[(D.trend == "choppy") & (D.agit == "calm") & (D.z > 0) & (D.z <= 1)]
    out["choppy calm 0<z<=1 by year"] = cc.groupby("year").apply(dayt).round(3)
    out["choppy calm 0<z<=1 by coin"] = cc.groupby("coin").apply(dayt).round(3)
    # rising big up days by year
    ru = D[(D.trend == "rising") & (D.z > 2)]
    out["rising z>2 by year"] = ru.groupby("year").apply(dayt).round(3)
    out["rising z>2 by agit"] = ru.groupby("agit").apply(dayt).round(3)
    # close location on down days in choppy
    cd = D[(D.trend == "choppy") & (D.z < -0.5)].copy()
    cd["clvq"] = pd.cut(cd["clv"], [0, 0.25, 0.5, 0.75, 1.0], include_lowest=True)
    out["choppy down days z<-0.5 by close location"] = cd.groupby("clvq", observed=True).apply(dayt).round(3)
    # 5-day fall in choppy
    ch = D[D.trend == "choppy"].copy()
    ch["r5s"] = ch["r5"] / (ch["sd1"] * np.sqrt(5))
    ch["r5q"] = pd.cut(ch["r5s"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out["choppy next-day by 5-day scaled return"] = ch.groupby("r5q", observed=True).apply(dayt).round(3)
    return out
