def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 30:
                continue
            fr = b["funding_rate"].astype(float)
            m = fr.rolling(60, min_periods=20).mean()
            s = fr.rolling(60, min_periods=20).std()
            z = (fr - m) / s
            c = b["close"].astype(float).values
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in (1, 3, 5, 10, 20):
                for i in range(0, len(b) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, day=day.iloc[i],
                                     year=day.iloc[i].year,
                                     z=z.iloc[i], fr=fr.iloc[i],
                                     ret=c[i + h] / c[i] - 1,
                                     trend=b["regime_trend"].iloc[i],
                                     agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["z", "ret"])
    df["ex"] = df["ret"] - df.groupby(["coin", "h"])["ret"].transform("mean")

    def clt(x, y, d):
        # slope of y on x with day-clustered t
        x = np.asarray(x, float); y = np.asarray(y, float)
        xc = x - x.mean()
        if len(x) < 10 or (xc ** 2).sum() == 0:
            return np.nan, np.nan, len(x)
        b = (xc * (y - y.mean())).sum() / (xc ** 2).sum()
        e = y - y.mean() - b * xc
        g = pd.Series(xc * e).groupby(np.asarray(d)).sum()
        G = len(g)
        var = (g ** 2).sum() / (xc ** 2).sum() ** 2 * G / max(G - 1, 1)
        return b, b / np.sqrt(var), len(x)

    out = {}
    r = []
    for h, g in df.groupby("h"):
        b, t, n = clt(g["z"], g["ex"], g["day"])
        r.append(dict(h=h, slope_all_z=b, t=t, n=n))
    out["slope ex on z (full z, both sides), by horizon"] = pd.DataFrame(r)

    df["zq"] = pd.cut(df["z"], [-np.inf, -2, -1, -0.5, 0.5, 1, 2, np.inf])
    q = df.groupby(["h", "zq"], observed=True)["ex"].agg(["mean", "count", lambda v: v.mean() / v.std() * np.sqrt(len(v))])
    q.columns = ["mean_ex", "n", "t"]
    out["excess return by z bucket and horizon"] = q.reset_index()

    g5 = df[df.h == 5]
    r = []
    for key, g in g5.groupby("trend"):
        b, t, n = clt(g["z"], g["ex"], g["day"])
        r.append(dict(trend=key, slope=b, t=t, n=n, mean_ex_zlow=g.loc[g.z < -1, "ex"].mean(), mean_ex_zhigh=g.loc[g.z > 1, "ex"].mean()))
    out["h5 by trend"] = pd.DataFrame(r)
    r = []
    for key, g in g5.groupby("agit"):
        b, t, n = clt(g["z"], g["ex"], g["day"])
        r.append(dict(agit=key, slope=b, t=t, n=n))
    out["h5 by agitation"] = pd.DataFrame(r)
    r = []
    for key, g in g5.groupby("coin"):
        b, t, n = clt(g["z"], g["ex"], g["day"])
        r.append(dict(coin=key, slope=b, t=t, n=n))
    out["h5 by coin"] = pd.DataFrame(r)
    r = []
    for key, g in g5.groupby("w"):
        b, t, n = clt(g["z"], g["ex"], g["day"])
        r.append(dict(w=key, slope=b, t=t, n=n))
    out["h5 by window"] = pd.DataFrame(r)
    # raw funding level (sign) rather than z
    df["frq"] = pd.qcut(df["fr"].rank(method="first"), 5, labels=False)
    out["excess by raw funding quintile, h5 and h10"] = df[df.h.isin([5, 10])].groupby(["h", "frq"])["ex"].agg(["mean", "count"]).reset_index()
    r = []
    for h, g in df.groupby("h"):
        b, t, n = clt(g["fr"], g["ex"], g["day"])
        r.append(dict(h=h, slope_raw_fr=b, t=t, n=n))
    out["slope ex on raw funding by horizon"] = pd.DataFrame(r)
    return out
