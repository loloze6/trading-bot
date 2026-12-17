def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            f = b["funding_rate"].astype(float)
            m = f.rolling(90, min_periods=20).mean().shift(1)
            s = f.rolling(90, min_periods=20).std().shift(1)
            z = (m - f) / s
            r1 = c.pct_change()
            r3p = c / c.shift(3) - 1
            n = len(b)
            fc = b["forecast"].astype(float)
            for h in (3, 5, 10):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     fwd=fwd.iloc[i], z=z.iloc[i], r1=r1.iloc[i], r3p=r3p.iloc[i],
                                     fc=fc.iloc[i], trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["u"] = d["fwd"] - d["drift"]
    d = d.dropna(subset=["z", "u"])
    def ct(g):
        x = g.groupby("day")["u"].sum()
        G = len(x); n = len(g)
        if n < 3: return pd.Series(dict(n=n, days=G, mean=np.nan, t=np.nan))
        mu = g["u"].mean()
        dev = (g["u"] - mu).groupby(g["day"]).sum()
        se = np.sqrt((dev**2).sum() * G / max(G - 1, 1)) / n
        return pd.Series(dict(n=n, days=G, mean=mu, t=mu / se))
    out = {}
    d["zq"] = d.groupby("h")["z"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["z quintile x h (q4 funding far below, clustered t)"] = d.groupby(["h", "zq"]).apply(ct)
    out["spearman z vs u by h"] = d.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g.z, g.u)[:2], index=["rho", "p"]))
    lo = d[d.zq == 4]
    out["far below (zq4) x down/up day"] = lo.groupby(["h", lo.r1 > 0]).apply(ct)
    out["far below h3 by window"] = lo[lo.h == 3].groupby("w").apply(ct)
    out["far below h3 by trend"] = lo[lo.h == 3].groupby("trend").apply(ct)
    out["far below h3 by agit"] = lo[lo.h == 3].groupby("agit").apply(ct)
    out["far below h3 by coin"] = lo[lo.h == 3].groupby("coin").apply(ct)
    hi = d[d.zq == 0]
    out["far above (zq0) h5 by window"] = hi[hi.h == 5].groupby("w").apply(ct)
    out["far above (zq0) x down/up day"] = hi.groupby(["h", hi.r1 > 0]).apply(ct)
    d3 = d[d.h == 3]
    out["h3 z>0 graded within: z tercile among z>0"] = d3[d3.z > 0].assign(t3=lambda x: pd.qcut(x.z.rank(method="first"), 3, labels=False)).groupby("t3").apply(ct)
    out["h3 past 3d fall x z>0"] = d3.groupby([d3.r3p > 0, d3.z > 0]).apply(ct)
    out["h3 forecast>0 bars"] = d3.groupby(d3.fc > 0).apply(ct)
    return out
