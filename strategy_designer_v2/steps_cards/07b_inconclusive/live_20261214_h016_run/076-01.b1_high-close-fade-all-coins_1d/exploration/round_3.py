def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:]/c[:-1]-1)
        mu1 = np.nanmean(np.concatenate(allr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            h = b["high"].astype(float).values; l = b["low"].astype(float).values
            v = b["volume"].astype(float).values
            rng = (h - l)/c
            cl = np.where(h > l, 2*(c-l)/(h-l) - 1, np.nan)
            rr = pd.Series(rng).rolling(20, min_periods=10).mean().shift(1).values
            vv = pd.Series(v).rolling(20, min_periods=10).mean().shift(1).values
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                rows.append(dict(coin=coin, w=w, i=i, day=ts[i].normalize(),
                                 trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                 cl=cl[i], rrel=rng[i]/rr[i] if rr[i] > 0 else np.nan,
                                 vrel=v[i]/vv[i] if vv[i] > 0 else np.nan,
                                 rp=c[i]/c[i-1]-1 if i >= 1 else np.nan,
                                 r1=c[i+1]/c[i]-1 if i+1 < n else np.nan,
                                 r2=c[i+2]/c[i]-1 if i+2 < n else np.nan, mu1=mu1))
    df = pd.DataFrame(rows)
    df["ex1"] = -(df["r1"] - df["mu1"])
    df["ex2"] = -(df["r2"] - 2*df["mu1"])
    def cl_t(g, col="ex1"):
        g = g.dropna(subset=[col])
        m = g[col].mean()
        d = g.groupby("day")[col].apply(lambda x: (x - m).sum())
        D = len(d)
        se = np.sqrt((d**2).sum()*D/(D-1))/len(g) if D > 1 else np.nan
        return pd.Series(dict(n=len(g), days=D, mean=m, t=m/se if se else np.nan))
    out = {}
    ca = df[(df.trend=="choppy") & (df.ag=="agitated")].dropna(subset=["cl","r1"]).copy()
    hi = ca[ca.cl > 0.6].copy()
    out["CA cl>0.6 by range vs 20d mean (terciles)"] = hi.dropna(subset=["rrel"]).assign(
        q=lambda x: pd.qcut(x.rrel, 3, labels=["narrow","mid","wide"])).groupby("q").apply(cl_t)
    out["CA cl>0.6 by volume vs 20d mean (terciles)"] = hi.dropna(subset=["vrel"]).assign(
        q=lambda x: pd.qcut(x.vrel, 3, labels=["low","mid","high"])).groupby("q").apply(cl_t)
    out["CA cl>0.6 by day return (terciles)"] = hi.dropna(subset=["rp"]).assign(
        q=lambda x: pd.qcut(x.rp, 3, labels=["small","mid","large"])).groupby("q").apply(cl_t)
    g2 = ca[(ca.i % 2 == 0) & (ca.cl > 0.6)]
    out["CA cl>0.6, 2-day horizon (grid)"] = cl_t(g2, "ex2")
    return out
