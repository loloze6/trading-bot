def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b); c = b["close"].values.astype(float)
            h = b["high"].values.astype(float); l = b["low"].values.astype(float); o = b["open"].values.astype(float)
            r1 = pd.Series(c).pct_change().values
            vol30 = pd.Series(r1).rolling(30, min_periods=15).std().values
            fr = pd.Series(b["funding_rate"].values.astype(float))
            gap = fr - fr.shift(1).rolling(90, min_periods=30).mean()
            gapz = gap / gap.rolling(91, min_periods=23).std()
            for t in range(0, n - 7, 7):
                rows.append(dict(coin=coin, w=w, day=str(b["timestamp"].iloc[t])[:10],
                    fwd7=c[t+7]/c[t]-1, fwd3=(c[t+3]/c[t]-1),
                    back1=r1[t] if t >= 1 else np.nan,
                    back1z=(r1[t]/vol30[t]) if t >= 1 else np.nan,
                    clpos=(c[t]-l[t])/(h[t]-l[t]) if h[t] > l[t] else np.nan,
                    fc=b["forecast"].iloc[t], gapz=gapz.iloc[t], vol=vol30[t],
                    trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t]))
    df = pd.DataFrame(rows)
    df["ex"] = df["fwd7"] - df.groupby("coin")["fwd7"].transform("mean")
    df["ex3"] = df["fwd3"] - df.groupby("coin")["fwd3"].transform("mean")
    def clslope(d, x, y="ex"):
        d = d.dropna(subset=[x, y])
        if len(d) < 20: return (len(d), np.nan, np.nan, 0)
        X = d[x].values - d[x].mean(); Y = d[y].values - d[y].mean()
        b = (X*Y).sum()/(X*X).sum(); e = Y - b*X
        s = pd.Series(X*e).groupby(d["day"].values).sum()
        G = len(s); se = np.sqrt((s**2).sum()*G/(G-1))/(X*X).sum()
        return (len(d), b*100, b/se, G)
    out = {}
    res = {}
    for nm, x in [("back1z", "back1z"), ("back1", "back1"), ("clpos", "clpos"), ("vol", "vol"), ("fc", "fc"), ("gapz", "gapz")]:
        res[nm+" ->7d"] = clslope(df, x); res[nm+" ->3d"] = clslope(df, x, "ex3")
    out["pooled day-clustered slopes (n, slope%, t, days)"] = pd.DataFrame(res, index=["n","slope_%","t","days"]).T
    res = {}
    for w, s in df.groupby("w"):
        res[w+" back1z"] = clslope(s, "back1z"); res[w+" vol"] = clslope(s, "vol")
    out["by window"] = pd.DataFrame(res, index=["n","slope_%","t","days"]).T
    res = {}
    for c, s in df.groupby("coin"):
        res[c] = clslope(s, "back1z")[:3]
    out["back1z slope by coin"] = pd.DataFrame(res, index=["n","slope_%","t"]).T
    d = df.copy(); d["reg"] = d["trend"] + " " + d["agit"]
    res = {}
    for r, s in d.groupby("reg"):
        res[r+" back1z"] = clslope(s, "back1z"); res[r+" gapz"] = clslope(s, "gapz")
    out["by regime (clustered)"] = pd.DataFrame(res, index=["n","slope_%","t","days"]).T
    fa = d[d["reg"] == "falling agitated"]
    res = {}
    for w, s in fa.groupby("w"):
        res[w] = (len(s), clslope(s, "fc")[2] if len(s) >= 20 else np.nan, s["ex"].mean()*100)
    out["falling agitated by window (n, fc t, mean ex%)"] = pd.DataFrame(res, index=["n","fc_t","mean_ex%"]).T
    # big down day: bottom quintile per coin of back1z, by window
    dd = df.dropna(subset=["back1z"]).copy()
    dd["q"] = dd.groupby("coin")["back1z"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    g = dd[dd["q"] == 0].groupby("w")["ex"]
    out["bottom back1z quintile by window"] = pd.DataFrame({"n": g.size(), "mean_ex%": g.mean()*100})
    g = dd.groupby("q")["ex3"]
    out["back1z quintile -> 3d ex"] = pd.DataFrame({"n": g.size(), "mean%": g.mean()*100, "t": g.mean()/(g.std()/np.sqrt(g.size()))})
    return out
