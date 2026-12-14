def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].values
            r1 = np.r_[c[1:]/c[:-1]-1, np.nan]
            allret.append(r1[:-1])
        cm = np.nanmean(np.concatenate(allret)) if allret else np.nan
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].values; n = len(c)
            rng = (b["high"]-b["low"]).values
            loc = np.where(rng>0, (2*(b["close"]-b["low"]).values/np.where(rng>0,rng,1)-1), np.nan)
            ret = (b["close"]/b["close"].shift(1)-1).values
            for h in (1,2,3,5):
                fr = np.full(n, np.nan)
                fr[:n-h] = c[h:]/c[:-h]-1
                for i in range(0, n, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, loc=loc[i], fr=fr[i], cm=cm*h,
                                     ret=ret[i], fc=b["forecast"].iloc[i],
                                     ts=b["timestamp"].iloc[i],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    d = pd.DataFrame(rows).dropna(subset=["fr","loc"])
    d["ex"] = d["fr"] - d["cm"]
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    d["yr"] = pd.to_datetime(d["ts"]).dt.year
    d["reg"] = d["tr"].astype(str)+" "+d["ag"].astype(str)
    d["lb"] = pd.cut(d["loc"], [-1.01,-0.6,-0.2,0.2,0.6,0.8,0.9,1.01])
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex_pct=100*g["ex"].mean(),
                              t=g["ex"].mean()/(g["ex"].std(ddof=1)/np.sqrt(len(g))) if len(g)>2 else np.nan))
    out = {}
    ca = d[d["reg"]=="choppy agitated"]
    for h in (1,2,3,5):
        out[f"CA h{h} by loc bin"] = ca[ca.h==h].groupby("lb", observed=True).apply(summ)
    d1 = d[d.h==1]
    out["h1 by regime, loc>0.8"] = d1[d1["loc"]>0.8].groupby("reg").apply(summ)
    out["h1 by regime, corr loc-ex"] = d1.groupby("reg").apply(lambda g: pd.Series(dict(n=len(g), r=g["loc"].corr(g["ex"]), t=g["loc"].corr(g["ex"])*np.sqrt((len(g)-2)/(1-g["loc"].corr(g["ex"])**2)))))
    ca1 = ca[ca.h==1]
    out["CA h1 loc>0.8 by coin"] = ca1[ca1["loc"]>0.8].groupby("coin").apply(summ)
    out["CA h1 loc>0.8 by window"] = ca1[ca1["loc"]>0.8].groupby("w").apply(summ)
    out["CA h1 loc>0.8 by day-ret sign"] = ca1[ca1["loc"]>0.8].groupby(np.sign(ca1.loc[ca1["loc"]>0.8,"ret"])).apply(summ)
    out["CA h1 fc<-2 vs not"] = ca1.groupby(pd.cut(ca1["fc"],[-21,-10,-2,-0.0001,0.0001,21]), observed=True).apply(summ)
    out["agitated any trend h1 corr"] = d1[d1.ag=="agitated"].groupby("tr").apply(lambda g: pd.Series(dict(n=len(g), r=g["loc"].corr(g["ex"]))))
    return out
