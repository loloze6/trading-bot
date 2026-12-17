def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            allr.append(c[1:]/c[:-1]-1)
        cmean = np.nanmean(np.concatenate(allr)) if allr else 0
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            r1 = np.r_[np.nan, c[1:]/c[:-1]-1]
            mk = df["market_return"].astype(float).values
            gap = r1 - mk
            fc = df["forecast"].astype(float).values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            day = pd.to_datetime(df["timestamp"]).dt.floor("D").values
            for i in range(n):
                fw = {}
                for h in (1,2,3,5):
                    fw[h] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(dict(coin=coin, w=w, i=i, yr=yr[i], day=day[i], fc=fc[i], mk=mk[i], gap=gap[i],
                                 trend=df["regime_trend"].iloc[i], agi=df["regime_agitation"].iloc[i],
                                 cm=cmean, f1=fw[1], f2=fw[2], f3=fw[3], f5=fw[5]))
    D = pd.DataFrame(rows)
    def tstat(sub, col, h=1):
        s = sub.dropna(subset=[col])
        if len(s) < 5: return pd.Series(dict(n=len(s), mean=np.nan, t=np.nan))
        e = s[col] - s["cm"]*h
        m = e.mean()
        ds = (e - m).groupby(s["day"]).sum()
        se = np.sqrt((ds**2).sum())/len(e)
        return pd.Series(dict(n=len(e), days=s["day"].nunique(), mean=m, t=m/se if se>0 else np.nan))
    cases = D[D.fc > 0]
    out = {}
    out["all cases h1"] = tstat(cases, "f1")
    out["by coin"] = cases.groupby("coin").apply(lambda s: tstat(s, "f1"))
    out["by window"] = cases.groupby("w").apply(lambda s: tstat(s, "f1"))
    out["by agitation"] = cases.groupby("agi").apply(lambda s: tstat(s, "f1"))
    cases = cases.copy()
    cases["fq"] = pd.qcut(cases["fc"], 4, labels=False, duplicates="drop")
    out["by forecast quartile"] = cases.groupby("fq").apply(lambda s: tstat(s, "f1"))
    cases["mq"] = pd.qcut(cases["mk"], 3, labels=False)
    out["by market move tercile (0 = deepest fall)"] = cases.groupby("mq").apply(lambda s: tstat(s, "f1"))
    # horizons on grid
    hz = {}
    for h in (1,2,3,5):
        g = D[(D.i % h == 0) & (D.fc > 0)]
        hz[h] = tstat(g, f"f{h}", h)
    out["horizons on grid"] = pd.DataFrame(hz).T
    # other situations in rising regime (raw gap, no standardisation)
    R = D[(D.trend == "rising")].copy()
    R["sit"] = np.select([(R.mk<0)&(R.gap<0),(R.mk<0)&(R.gap>0),(R.mk>0)&(R.gap<0),(R.mk>0)&(R.gap>0)],
                         ["mkdown_lag","mkdown_lead","mkup_lag","mkup_lead"], "other")
    out["rising: situations h1"] = R.groupby("sit").apply(lambda s: tstat(s, "f1"))
    A = D[D.trend.isin(["rising","falling","choppy"])].copy()
    A["sit"] = np.where((A.mk<0)&(A.gap<0), "mkdown_lag", "rest")
    out["mkdown_lag by trend h1"] = A[A.sit=="mkdown_lag"].groupby("trend").apply(lambda s: tstat(s, "f1"))
    out["mkdown_lag by trend h3 grid"] = A[(A.sit=="mkdown_lag")&(A.i%3==0)].groupby("trend").apply(lambda s: tstat(s, "f3", 3))
    return out
