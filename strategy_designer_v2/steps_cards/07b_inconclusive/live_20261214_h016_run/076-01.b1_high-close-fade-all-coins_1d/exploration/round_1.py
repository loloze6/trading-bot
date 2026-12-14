def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean daily return over all windows
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:]/c[:-1]-1)
        mu1 = np.nanmean(np.concatenate(allr)) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            h = b["high"].astype(float).values; l = b["low"].astype(float).values
            rng = h - l
            cl = np.where(rng > 0, 2*(c-l)/rng - 1, np.nan)
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                r1 = c[i+1]/c[i]-1 if i+1 < n else np.nan
                r3 = c[i+3]/c[i]-1 if i+3 < n else np.nan
                r5 = c[i+5]/c[i]-1 if i+5 < n else np.nan
                rows.append(dict(coin=coin, w=w, i=i, day=ts[i].normalize(), year=ts[i].year,
                                 trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                 cl=cl[i], rng=rng[i]/c[i], r1=r1, r3=r3, r5=r5, mu1=mu1,
                                 fc=b["forecast"].iloc[i]))
    df = pd.DataFrame(rows)
    df["ex1"] = -(df["r1"] - df["mu1"])  # short-direction excess
    ca = df[(df.trend=="choppy") & (df.ag=="agitated")].dropna(subset=["cl","r1"])
    out = {}
    ca = ca.copy()
    ca["clq"] = pd.cut(ca["cl"], [-1.01,-0.6,-0.2,0.2,0.6,1.01])
    def cl_t(g, col="ex1"):
        d = g.groupby("day")[col].apply(lambda x: (x - g[col].mean()).sum())
        D = len(d); m = g[col].mean()
        se = np.sqrt((d**2).sum()*D/(D-1))/len(g) if D > 1 else np.nan
        return pd.Series(dict(n=len(g), days=D, mean=m, t=m/se if se else np.nan))
    out["CA by close-location bin (short excess next day)"] = ca.groupby("clq").apply(cl_t)
    hi = ca[ca.cl > 0]
    out["CA high closes by coin"] = hi.groupby("coin").apply(cl_t)
    out["CA high closes by year"] = hi.groupby("year").apply(cl_t)
    out["CA high closes by window"] = hi.groupby("w").apply(cl_t)
    hi = hi.copy()
    hi["rngq"] = pd.qcut(hi["rng"], 3, labels=["narrow","mid","wide"])
    out["CA high closes by day range tercile"] = hi.groupby("rngq").apply(cl_t)
    # other regimes, high close > 0.6
    df2 = df.dropna(subset=["cl","r1"]).copy()
    df2["reg"] = df2.trend.astype(str)+"_"+df2.ag.astype(str)
    out["all regimes, close loc > 0.6"] = df2[df2.cl > 0.6].groupby("reg").apply(cl_t)
    # horizons on non-overlapping grids, CA high closes
    res = {}
    for hh, col in [(3,"r3"),(5,"r5")]:
        g = ca[(ca.i % hh == 0) & (ca.cl > 0)].dropna(subset=[col]).copy()
        g["exh"] = -(g[col] - g["mu1"]*hh)
        res[hh] = cl_t(g, "exh")
    out["CA high closes, longer horizons (grid)"] = pd.DataFrame(res).T
    # high closes with the market's own move: previous-day return sign
    return out
