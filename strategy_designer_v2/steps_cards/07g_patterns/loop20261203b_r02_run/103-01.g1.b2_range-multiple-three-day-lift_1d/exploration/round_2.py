def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = b["high"] - b["low"]
            b["rm"] = rng / rng.rolling(20, min_periods=20).mean()
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["vr"] = b["volume"] / b["volume"].rolling(20, min_periods=20).mean()
            b["lvr"] = np.log(b["vr"])
            b["r10p"] = b["close"] / b["close"].shift(10) - 1
            b["rng_sd20"] = (rng / b["close"]) / (np.log(b["close"]).diff().rolling(20, min_periods=20).std())
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for h in (1, 3, 5, 10):
                f = b["close"].shift(-h) / b["close"] - 1
                for i in range(0, n, h):
                    if i + h >= n:
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, ret=f.iloc[i], rm=b["rm"].iloc[i], clv=b["clv"].iloc[i],
                                     vr=b["vr"].iloc[i], lvr=b["lvr"].iloc[i], r10p=b["r10p"].iloc[i],
                                     day=str(ts.iloc[i].date()), tr=b["regime_trend"].iloc[i],
                                     ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["ex"] = df["ret"] - df.groupby(["coin", "h"])["ret"].transform("mean")
    cc = df[(df.tr == "choppy") & (df.ag == "calm")]

    def cl_t(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10:
            return (len(g), np.nan, np.nan)
        xd = g[x] - g[x].mean()
        beta = (xd * (g["ex"] - g["ex"].mean())).sum() / (xd ** 2).sum()
        res = g["ex"] - g["ex"].mean() - beta * xd
        s = (xd * res).groupby(g["day"]).sum()
        G = len(s)
        var = (s ** 2).sum() * G / (G - 1) / ((xd ** 2).sum() ** 2)
        return (len(g), beta, beta / np.sqrt(var))

    rr = []
    for h in (1, 3, 5, 10):
        g = cc[cc.h == h]
        for x in ("rm", "clv", "lvr", "r10p"):
            n_, b_, t_ = cl_t(g, x)
            rr.append(dict(h=h, x=x, n=n_, slope=b_, t=t_))
    out["choppy calm slopes (day-clustered t)"] = pd.DataFrame(rr).set_index(["h", "x"])
    # same on all regimes for comparison
    rr = []
    for h in (3, 5):
        g = df[df.h == h]
        for x in ("rm", "clv", "lvr"):
            n_, b_, t_ = cl_t(g, x)
            rr.append(dict(h=h, x=x, n=n_, slope=b_, t=t_))
    out["all regimes slopes"] = pd.DataFrame(rr).set_index(["h", "x"])
    # volume ratio quintiles in choppy calm
    for h in (3, 5):
        g = cc[cc.h == h].dropna(subset=["lvr"]).copy()
        g["q"] = pd.qcut(g["lvr"], 4, labels=False)
        out[f"h{h} cc by volume quartile"] = g.groupby("q")["ex"].agg(["count", "mean", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))])
    # book: largest gains/losses on days in position, context
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; D.append(d)
    D = pd.concat(D).dropna(subset=["book_return"])
    act = D[D["book_return"] != 0]
    out["book active days"] = pd.Series({"n": len(act), "mean": act.book_return.mean(), "share of sum from top 10 days": act.book_return.nlargest(10).sum() / act.book_return.sum(), "share lost bottom 10": act.book_return.nsmallest(10).sum() / act.book_return.sum()})
    out["book active by coin"] = act.groupby("coin")["book_return"].agg(["count", "mean", "sum"])
    return out
