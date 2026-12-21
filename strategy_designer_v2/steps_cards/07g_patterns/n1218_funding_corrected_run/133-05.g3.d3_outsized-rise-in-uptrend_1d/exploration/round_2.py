def explore(data):
    import numpy as np, pandas as pd
    H = 5
    rows = []
    coin_means = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                allr.append(c[i + H] / c[i] - 1)
        coin_means[coin] = (np.mean(allr), np.std(allr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            mabs = r1.abs().rolling(20).mean()
            sc = r1 / mabs
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            r60 = c / c.shift(60) - 1
            vol20 = r1.rolling(20).std()
            fwd = c.shift(-H) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b) - H, H):
                rows.append(dict(coin=coin, w=w, sc=sc.iloc[i], r5=r5.iloc[i], r20=r20.iloc[i], r60=r60.iloc[i],
                                 vol20=vol20.iloc[i], fwd=fwd.iloc[i], tr=b["regime_trend"].iloc[i],
                                 ag=b["regime_agitation"].iloc[i], yr=ts.iloc[i].year,
                                 day=ts.iloc[i].normalize()))
    df = pd.DataFrame(rows).dropna(subset=["sc", "r20", "fwd", "vol20"])
    df["ex"] = df["fwd"] - df["coin"].map(lambda k: coin_means[k][0])
    df["r20v"] = df["r20"] / (df["vol20"] * np.sqrt(20))
    df["r5v"] = df["r5"] / (df["vol20"] * np.sqrt(5))

    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 30:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        X = g[x].values - g[x].mean()
        y = g["ex"].values - g["ex"].mean()
        b = (X * y).sum() / (X * X).sum()
        e = y - b * X
        s = pd.Series(X * e).groupby(g["day"].values).sum()
        se = np.sqrt((s ** 2).sum()) / (X * X).sum()
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), slope=b, t=b / se))

    out = {}
    subsets = {
        "all": df,
        "falling_calm": df[(df.tr == "falling") & (df.ag == "calm")],
        "choppy_calm": df[(df.tr == "choppy") & (df.ag == "calm")],
        "choppy_agitated": df[(df.tr == "choppy") & (df.ag == "agitated")],
        "calm_any": df[df.ag == "calm"],
        "agitated_any": df[df.ag == "agitated"],
        "rising_any": df[df.tr == "rising"],
    }
    res = []
    for name, g in subsets.items():
        for x in ["r20v", "r5v", "sc"]:
            s = slope(g, x); s["set"] = name; s["x"] = x
            res.append(s)
    out["slopes"] = pd.DataFrame(res).set_index(["set", "x"])
    # tested idea by agitation: up days with r20>0, slope on sc
    up = df[(df.sc > 0) & (df.r20 > 0)]
    res = []
    for name, g in {"up_all": up, "up_agitated": up[up.ag == "agitated"], "up_calm": up[up.ag == "calm"],
                    "up_unknownag": up[up.ag == "unknown"], "up_rising": up[up.tr == "rising"],
                    "up_choppy": up[up.tr == "choppy"], "up_falling": up[up.tr == "falling"]}.items():
        s = slope(g, "sc"); s["set"] = name; res.append(s)
    out["tested_idea_by_regime"] = pd.DataFrame(res).set_index("set")
    # stability by year of the falling calm and calm-any mean ex
    fc = subsets["falling_calm"]
    out["falling_calm_by_year"] = fc.groupby("yr")["ex"].agg(["count", "mean"])
    cc = subsets["calm_any"]
    out["calm_by_year_r20v_slope"] = cc.groupby("yr").apply(lambda g: slope(g, "r20v"))
    ag = subsets["agitated_any"]
    out["agitated_by_year_r20v_slope"] = ag.groupby("yr").apply(lambda g: slope(g, "r20v"))
    out["calm_r20v_quintiles"] = cc.groupby(pd.qcut(cc["r20v"], 5, labels=False))["ex"].agg(["count", "mean"])
    out["agitated_r20v_quintiles"] = ag.groupby(pd.qcut(ag["r20v"], 5, labels=False))["ex"].agg(["count", "mean"])
    return out
