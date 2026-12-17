def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; hi_a = df["high"].values; lo_a = df["low"].values
            n = len(c)
            for h in (5, 10, 20):
                for i in range(0, n-h, h):
                    if i < 20: continue
                    hi = hi_a[i-19:i+1].max(); lo = lo_a[i-19:i+1].min()
                    pos = (c[i]-lo)/(hi-lo) if hi > lo else np.nan
                    r = np.diff(np.log(c[i-20:i+1]))
                    sd = r.std(ddof=1)
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ret=c[i+h]/c[i]-1,
                                     prev20=c[i]/c[i-20]-1, z20=np.log(c[i]/c[i-20])/(sd*np.sqrt(20)) if sd>0 else np.nan,
                                     pos=pos, trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                                     day=pd.Timestamp(df["timestamp"].iloc[i]).floor("D"),
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    R = pd.DataFrame(rows)
    R["ex"] = R["ret"] - R.groupby(["coin","h"])["ret"].transform("mean")
    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, days=np.nan))
        res = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=res.slope, t=res.slope/res.stderr, days=g["day"].nunique()))
    for x in ["pos", "z20", "prev20"]:
        out[f"slope ex on {x}, by h/trend/agit"] = R.groupby(["h","agit","trend"]).apply(lambda g: slope(g, x)).loc[(slice(None), ["calm","agitated"]), :]
    C = R[(R.agit=="calm")]
    for h in (5,10,20):
        S = C[C.h==h].copy()
        S["posq"] = pd.qcut(S["pos"], 4, labels=False, duplicates="drop")
        def m(g):
            d = g.groupby("day")["ex"].sum()
            return pd.Series(dict(n=len(g), days=len(d), mean=g["ex"].mean(), t_day=d.mean()/(d.std(ddof=1)/np.sqrt(len(d)))))
        out[f"calm h{h} by pos quartile"] = S.groupby("posq").apply(m)
        out[f"calm h{h} choppy+falling by pos quartile"] = S[S.trend.isin(["choppy","falling"])].groupby("posq").apply(m)
    S = C[C.h==10].copy()
    out["calm h10 slope on pos, by year"] = S.groupby("year").apply(lambda g: slope(g, "pos"))
    out["calm h10 slope on pos, by coin"] = S.groupby("coin").apply(lambda g: slope(g, "pos"))
    return out
