def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float); v = df["volume"].astype(float)
            o = df["open"].astype(float); hi = df["high"].astype(float); lo = df["low"].astype(float)
            n = len(df)
            mv = v.shift(1).rolling(30, min_periods=20).mean()
            lvr = np.log(v / mv)
            r1 = c / c.shift(1) - 1
            r7p = c / c.shift(7) - 1
            r60p = c / c.shift(60) - 1
            rngpos = (c - lo) / (hi - lo)
            sd30 = r1.rolling(30, min_periods=20).std()
            lvr3 = np.log(v.rolling(3).mean() / mv)
            for h in (1, 3, 7):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=str(df["timestamp"].iloc[i])[:10],
                                     wd=pd.Timestamp(df["timestamp"].iloc[i]).weekday(),
                                     lvr=lvr.iloc[i], lvr3=lvr3.iloc[i], r1=r1.iloc[i], r7p=r7p.iloc[i],
                                     r60p=r60p.iloc[i], rng=rngpos.iloc[i], sd30=sd30.iloc[i],
                                     fwd=fwd.iloc[i], pos=df["postRebalance_current_allocation"].iloc[i]))
    D = pd.DataFrame(rows)
    D["ex"] = D["fwd"] - D.groupby(["coin", "h"])["fwd"].transform("mean")
    def dt(g):
        s = g.groupby("day")["ex"].apply(lambda x: (x).sum())
        n = g["ex"].count()
        if n < 5: return pd.Series(dict(n=n, mean=np.nan, t=np.nan))
        m = g["ex"].mean()
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev**2).sum()) / n
        return pd.Series(dict(n=n, days=g["day"].nunique(), mean=m, t=m / se))
    out = {}
    D = D.dropna(subset=["lvr", "ex"])
    D["q"] = D.groupby(["coin", "h"])["lvr"].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))
    out["by lvr quintile and h"] = D.groupby(["h", "q"]).apply(dt)
    D["q3"] = D.groupby(["coin", "h"])["lvr3"].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))
    out["7d by 3-day lvr quintile"] = D[D.h == 7].groupby("q3").apply(dt)
    d7 = D[D.h == 7].copy()
    d7["updn"] = np.where(d7.r1 > 0, "up", "down")
    out["7d lvr q x day dir"] = d7.groupby(["updn", "q"]).apply(dt)
    d7["trend"] = pd.cut(d7.r60p, [-np.inf, -0.1, 0.1, np.inf], labels=["fall", "chop", "rise"])
    out["7d lvr q x trend"] = d7.groupby(["trend", "q"]).apply(dt)
    d7["rq"] = pd.qcut(d7.r7p.rank(method="first"), 5, labels=False)
    out["7d by prior 7d return q"] = d7.groupby("rq").apply(dt)
    d7["rngq"] = pd.qcut(d7.rng.rank(method="first"), 5, labels=False)
    out["7d by range pos q"] = d7.groupby("rngq").apply(dt)
    d1 = D[D.h == 1].copy()
    d1["r1q"] = pd.qcut(d1.r1.rank(method="first"), 5, labels=False)
    out["1d by today's return q"] = d1.groupby("r1q").apply(dt)
    out["1d by weekday"] = d1.groupby("wd").apply(dt)
    d3 = D[D.h == 3].copy()
    d3["r1q"] = pd.qcut(d3.r1.rank(method="first"), 5, labels=False)
    out["3d by today's return q"] = d3.groupby("r1q").apply(dt)
    # book
    br = []
    for coin, wins in data["days"].items():
        for w, df in wins.items():
            br.append(df.assign(coin=coin, w=w))
    B = pd.concat(br)
    out["book by window"] = B.groupby("w").agg(mean_book=("book_return", "mean"), mean_coin=("coin_return", "mean"), n=("book_return", "count"))
    out["book by coin"] = B.groupby("coin").agg(mean_book=("book_return", "mean"), sd=("book_return", "std"), mean_coin=("coin_return", "mean"))
    out["corr book coin"] = float(B[["book_return", "coin_return"]].corr().iloc[0, 1])
    return out
