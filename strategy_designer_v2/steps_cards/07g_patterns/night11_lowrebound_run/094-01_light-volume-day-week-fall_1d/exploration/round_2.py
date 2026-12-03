def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    dog = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float); v = df["volume"].astype(float)
            o = df["open"].astype(float); hi = df["high"].astype(float); lo = df["low"].astype(float)
            n = len(df)
            mv = v.shift(1).rolling(30, min_periods=20).mean()
            lvr = np.log(v / mv)
            r1 = c / c.shift(1) - 1
            r60p = c / c.shift(60) - 1
            sd30 = r1.rolling(30, min_periods=20).std()
            rng = (c - lo) / (hi - lo)
            for h in (1, 2, 3):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=str(df["timestamp"].iloc[i])[:10],
                                     yr=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     lvr=lvr.iloc[i], r1=r1.iloc[i], r60p=r60p.iloc[i],
                                     z1=r1.iloc[i] / sd30.iloc[i] if sd30.iloc[i] > 0 else np.nan,
                                     rng=rng.iloc[i], fwd=fwd.iloc[i]))
            if coin == "DOGEUSD":
                pv = df["postRebalance_total_value"].astype(float)
                pr = pv / pv.shift(1) - 1
                dog.append(dict(w=w, max_coin_ret=r1.abs().max(), max_book_ret=pr.abs().max(),
                                min_value=pv.min(), max_alloc=df["postRebalance_current_allocation"].abs().max(),
                                min_close=c.min(), max_close=c.max()))
    D = pd.DataFrame(rows).dropna(subset=["lvr", "fwd"])
    D["ex"] = D["fwd"] - D.groupby(["coin", "h"])["fwd"].transform("mean")
    def dt(g):
        n = g["ex"].count()
        if n < 5: return pd.Series(dict(n=n, days=np.nan, mean=np.nan, t=np.nan))
        m = g["ex"].mean()
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev**2).sum()) / n
        return pd.Series(dict(n=n, days=g["day"].nunique(), mean=m, t=m / se))
    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        X = g[x] - g[x].mean(); y = g["ex"] - g["ex"].mean()
        b = (X * y).sum() / (X**2).sum()
        e = y - b * X
        s = (X * e).groupby(g["day"]).sum()
        se = np.sqrt((s**2).sum()) / (X**2).sum()
        return pd.Series(dict(n=len(g), slope=b, t=b / se))
    out = {}
    D["q"] = D.groupby(["coin", "h"])["lvr"].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))
    out["slope of fwd ex on lvr, by h"] = D.groupby("h").apply(lambda g: slope(g, "lvr"))
    d1 = D[D.h == 1].copy()
    d1["updn"] = np.where(d1.r1 > 0, "up", "down")
    out["1d: lvr q x day direction"] = d1.groupby(["updn", "q"]).apply(dt)
    out["1d: heavy q4 by year"] = d1[d1.q == 4].groupby("yr").apply(dt)
    out["1d: heavy q4 by coin"] = d1[d1.q == 4].groupby("coin").apply(dt)
    d1["trend"] = pd.cut(d1.r60p, [-np.inf, -0.1, 0.1, np.inf], labels=["fall", "chop", "rise"])
    out["1d: heavy q4 by trend"] = d1[d1.q == 4].groupby("trend").apply(dt)
    d1["zq"] = pd.qcut(d1.z1.rank(method="first"), 5, labels=False)
    out["1d: z-scored day return quintile"] = d1.groupby("zq").apply(dt)
    out["1d slope ex on z1 (down days)"] = slope(d1[d1.z1 < 0], "z1")
    out["1d slope ex on lvr x |z1| (heavy days)"] = slope(d1[d1.lvr > 0].assign(x=lambda g: g.lvr), "x")
    d2 = D[D.h == 2].copy()
    out["2d: lvr quintile"] = d2.groupby("q").apply(dt)
    out["doge"] = pd.DataFrame(dog)
    return out
