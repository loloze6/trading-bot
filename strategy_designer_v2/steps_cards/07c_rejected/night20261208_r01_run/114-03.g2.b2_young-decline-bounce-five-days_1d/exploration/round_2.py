def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            fall = (b["regime_trend"] == "falling").values
            run = np.zeros(len(b), dtype=int); cens = np.zeros(len(b), dtype=bool)
            r = 0; edge = False
            for i in range(len(b)):
                if fall[i]:
                    if r == 0: edge = (i == 0)
                    r += 1
                else:
                    r = 0; edge = False
                run[i] = r; cens[i] = edge
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "fall": fall,
                               "age": run, "cens": cens, "agit": b["regime_agitation"].values,
                               "rise10": c / c.shift(10) - 1,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values,
                               "year": pd.to_datetime(b["timestamp"]).dt.year.values})
            for h in (5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    def clus(y, x, day):
        m = ~(np.isnan(y) | np.isnan(x)); y, x, day = y[m], x[m], day[m]
        if len(y) < 10: return (len(y), np.nan, np.nan)
        xc = x - x.mean(); b = (xc * (y - y.mean())).sum() / (xc ** 2).sum()
        e = y - y.mean() - b * xc
        s = pd.Series(xc * e).groupby(pd.Series(day).values).sum()
        se = np.sqrt((s ** 2).sum()) / (xc ** 2).sum()
        return (len(y), b, b / se)
    def mt(x, day):
        s = pd.Series(x.values).groupby(pd.Series(day.values).values).sum()
        n = len(x)
        if n < 3: return (n, np.nan, np.nan)
        dev = (x - x.mean()).groupby(day.values).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return (n, x.mean(), x.mean() / se)
    for h in (5, 10):
        g = d[d["pos"] % h == 0].copy()
        hold = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(hold)
        gf = g[g["fall"] & ~g["cens"]].copy()
        gf["la"] = np.log(gf["age"])
        out[f"h{h} slope ex on log age (uncens)"] = pd.Series(clus(gf["ex"].values, gf["la"].values, gf["day"].values), index=["n", "slope", "t"])
        ga = g[g["fall"]].copy()
        ga["la"] = np.log(ga["age"])
        out[f"h{h} slope ex on log age (all, age lower bound)"] = pd.Series(clus(ga["ex"].values, ga["la"].values, ga["day"].values), index=["n", "slope", "t"])
        out[f"h{h} slope ex on rise10 (all fall)"] = pd.Series(clus(ga["ex"].values, ga["rise10"].values, ga["day"].values), index=["n", "slope", "t"])
        gf["young"] = np.where(gf["age"] <= 50, "young", "old")
        out[f"h{h} young/old by year (uncens)"] = gf.groupby(["year", "young"]).apply(lambda z: pd.Series(mt(z["ex"], z["day"]), index=["n", "mean", "t"])).unstack()
        out[f"h{h} young/old by coin (uncens)"] = gf.groupby(["coin", "young"]).apply(lambda z: pd.Series(mt(z["ex"], z["day"]), index=["n", "mean", "t"])).unstack()
        out[f"h{h} young/old clustered"] = gf.groupby("young").apply(lambda z: pd.Series(mt(z["ex"], z["day"]), index=["n", "mean", "t"]))
        gf["first20"] = np.where(gf["age"] <= 20, "a<=20", "a>20")
        out[f"h{h} young & first20 x rise sign"] = gf[gf["young"] == "young"].assign(rs=np.where(gf["rise10"] > 0, "up", "down")).groupby(["first20", "rs"]).apply(lambda z: pd.Series(mt(z["ex"], z["day"]), index=["n", "mean", "t"])).unstack()
    # periods of the falling state: count of uncensored periods
    d["start"] = d["fall"] & (d["age"] == 1)
    out["falling periods started inside windows"] = int(d["start"].sum())
    out["falling periods by coin"] = d[d["start"]].groupby("coin").size()
    return out
