def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = b["high"] - b["low"]
            b["rm"] = rng / rng.rolling(20, min_periods=20).mean()
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["r1"] = b["close"].pct_change()
            b["r10p"] = b["close"] / b["close"].shift(10) - 1
            b["vr"] = b["volume"] / b["volume"].rolling(20, min_periods=20).mean()
            b["rng_vs_close"] = rng / b["close"]
            ts = pd.to_datetime(b["timestamp"])
            b["wd"] = ts.dt.weekday
            b["year"] = ts.dt.year
            n = len(b)
            for h in (1, 3, 5, 10):
                f = b["close"].shift(-h) / b["close"] - 1
                pos = np.arange(n)
                grid = (pos % h == 0)
                for i in np.where(grid)[0]:
                    if i + h >= n:
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ret=f.iloc[i],
                                     rm=b["rm"].iloc[i], clv=b["clv"].iloc[i], r1=b["r1"].iloc[i],
                                     r10p=b["r10p"].iloc[i], vr=b["vr"].iloc[i],
                                     wd=b["wd"].iloc[i], year=b["year"].iloc[i],
                                     day=str(ts.iloc[i].date()),
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     alloc=b["postRebalance_current_allocation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["ret"].transform("mean")
    df["ex"] = df["ret"] - df["drift"]
    cc = df[(df.tr == "choppy") & (df.ag == "calm")].dropna(subset=["rm"])

    def summ(g):
        return pd.Series({"n": len(g), "mean_ex": g["ex"].mean(), "t": g["ex"].mean() / (g["ex"].std(ddof=1) / np.sqrt(len(g))) if len(g) > 2 else np.nan, "mean_tot": g["ret"].mean()})

    for h in (1, 3, 5, 10):
        g = cc[cc.h == h].copy()
        g["rmq"] = pd.qcut(g["rm"], 5, labels=False)
        out[f"h{h} by rm quintile"] = g.groupby("rmq").apply(summ)
    g = cc[cc.h == 3].copy()
    g["rmq"] = pd.qcut(g["rm"], 3, labels=["narrow", "mid", "wide"])
    g["dir"] = np.where(g["r1"] > 0, "up", "down")
    out["h3 rm x day dir"] = g.groupby(["rmq", "dir"]).apply(summ)
    g["clvq"] = pd.cut(g["clv"], [0, 0.33, 0.67, 1.0001], labels=["lowclose", "midclose", "highclose"], include_lowest=True)
    out["h3 rm x close loc"] = g.groupby(["rmq", "clvq"]).apply(summ)
    g["r10q"] = pd.qcut(g["r10p"], 3, labels=["down10", "flat10", "up10"])
    out["h3 rm x prior10"] = g.groupby(["rmq", "r10q"]).apply(summ)
    g["vrq"] = pd.qcut(g["vr"], 3, labels=["lowvol", "midvol", "highvol"])
    out["h3 rm x volume"] = g.groupby(["rmq", "vrq"]).apply(summ)
    out["h3 by weekday"] = g.groupby("wd").apply(summ)
    out["h3 by year"] = g.groupby("year").apply(summ)
    out["h3 by coin"] = g.groupby("coin").apply(summ)
    g5 = cc[cc.h == 5].copy()
    g5["clvq"] = pd.cut(g5["clv"], [0, 0.33, 0.67, 1.0001], labels=["lowclose", "midclose", "highclose"], include_lowest=True)
    out["h5 by close loc"] = g5.groupby("clvq").apply(summ)
    g5["r10q"] = pd.qcut(g5["r10p"], 3, labels=["down10", "flat10", "up10"])
    out["h5 by prior10"] = g5.groupby("r10q").apply(summ)
    # book: daily returns on regime days, largest gains/losses context
    drs = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            d = d.copy()
            d["tr"] = b["regime_trend"].values[:len(d)] if len(b) == len(d) else np.nan
            d["ag"] = b["regime_agitation"].values[:len(d)] if len(b) == len(d) else np.nan
            d["coin"] = coin
            drs.append(d)
    D = pd.concat(drs)
    out["book daily ret stats"] = D["book_return"].describe()
    return out
