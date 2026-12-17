def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c / c.shift(1))
            mr = b["market_return"].astype(float)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "lr": lr, "mr": mr, "gap": lr - mr,
                               "agit": b["regime_agitation"], "trend": b["regime_trend"],
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "year": pd.to_datetime(b["timestamp"]).dt.year})
            df["gsd"] = df["gap"].rolling(60, min_periods=20).std()
            df["gzr"] = df["gap"] / df["gsd"]
            for h in [1, 3, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
                fm = sum(mr.shift(-k) for k in range(1, h + 1))
                fl = np.log(c.shift(-h) / c)
                df[f"fg{h}"] = fl - fm  # future gap vs market
                df[f"fm{h}"] = fm
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    def clus(g, y, x):
        g = g.dropna(subset=[y, x])
        sl = stats.linregress(g[x], g[y])
        e = g[y] - (sl.intercept + sl.slope * g[x])
        xc = g[x] - g[x].mean()
        s = (xc * e).groupby(g["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (xc ** 2).sum()
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "slope": sl.slope, "t_day": sl.slope / se})
    res = {}
    for h in [1, 3, 5, 10]:
        g = d[d["pos"] % h == 0]
        res[f"futgap h{h} on gzr"] = clus(g, f"fg{h}", "gzr")
        res[f"raw h{h} on gzr"] = clus(g, f"f{h}", "gzr")
        res[f"raw h{h} on mr"] = clus(g, f"f{h}", "mr")
    out["slopes, day-clustered"] = pd.DataFrame(res).T
    g3 = d[d["pos"] % 3 == 0].copy()
    r = {}
    for a in ["agitated", "calm", "unknown"]:
        for s in ["pos", "neg"]:
            gg = g3[(g3["agit"] == a) & ((g3["gzr"] > 0) if s == "pos" else (g3["gzr"] < 0))]
            r[f"{a} gap{s} fg3"] = clus(gg, "fg3", "gzr")
    out["h3 future gap on gap, by agitation x side"] = pd.DataFrame(r).T
    r = {}
    for t in ["rising", "falling", "choppy"]:
        gg = g3[(g3["trend"] == t) & (g3["gzr"] > 0)]
        r[f"{t} outran fg3"] = clus(gg, "fg3", "gzr")
    out["h3 future gap, outran, by trend"] = pd.DataFrame(r).T
    # binned future gap h3 and h10 by gzr
    g3["b"] = pd.cut(g3["gzr"], [-99, -2, -1, 0, 1, 2, 99])
    out["h3 by gzr bin"] = g3.groupby("b", observed=True).agg(n=("fg3", "size"), fg3=("fg3", "mean"), f3=("f3", "mean"), fm3=("fm3", "mean"))
    g10 = d[d["pos"] % 10 == 0].copy()
    g10["b"] = pd.cut(g10["gzr"], [-99, -2, -1, 0, 1, 2, 99])
    out["h10 by gzr bin"] = g10.groupby("b", observed=True).agg(n=("fg10", "size"), fg10=("fg10", "mean"), f10=("f10", "mean"))
    # outran tail by year, h3 future gap
    tl = g3[g3["gzr"] > 1.5]
    out["h3 future gap, gzr>1.5, by year"] = tl.groupby("year")["fg3"].agg(["size", "mean"])
    # market's own day move: next-day coin return by market quintile
    g1 = d.dropna(subset=["mr", "f1"]).copy()
    g1["mq"] = pd.qcut(g1["mr"], 5, labels=False)
    out["h1 coin ret by market-day quintile"] = g1.groupby("mq").agg(n=("f1", "size"), mr=("mr", "mean"), f1=("f1", "mean"), fm1=("fm1", "mean"))
    return out
