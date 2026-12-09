def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); n=len(b)
            fwd={h:c.shift(-h)/c-1 for h in (5,10)}
            p10=c/c.shift(10)-1; p20=c/c.shift(20)-1; p40=c/c.shift(40)-1
            r1=c.pct_change(); vol=r1.rolling(20).std()*np.sqrt(20)
            fall=(b["regime_trend"]=="falling").astype(int)
            grp=(fall!=fall.shift()).cumsum()
            age=fall.groupby(grp).cumsum()
            startsAt0=grp==grp.iloc[0]
            for i in range(0,n,10):
                if i+10<n:
                    rows.append(dict(coin=coin,w=w,tr=b.regime_trend[i],ag=b.regime_agitation[i],
                        f10=fwd[10][i],p10=p10[i],p20=p20[i],p40=p40[i],vol=vol[i],
                        age=age[i] if not startsAt0[i] else np.nan,day=str(b.timestamp[i])[:10]))
    d=pd.DataFrame(rows)
    d["ex"]=d.f10-d.groupby("coin").f10.transform("mean")
    def summ(g):
        x=g.ex.dropna()
        if len(x)<3: return pd.Series(dict(n=len(x),mean=x.mean(),t=np.nan))
        dm=g.dropna(subset=["ex"]).groupby("day").ex.sum()
        tday=x.mean()*len(x)/ (np.sqrt(((dm - dm.index.map(g.dropna(subset=['ex']).groupby('day').ex.count())*x.mean())**2).sum())) if len(dm)>1 else np.nan
        return pd.Series(dict(n=len(x),days=len(dm),mean=x.mean(),t=x.mean()/(x.std()/np.sqrt(len(x))),t_day=tday))
    out={}
    ch=d[d.tr=="choppy"].dropna(subset=["p20","ex"]).copy()
    ch["z"]=ch.p20/ch.vol
    out["choppy p20 tercile x agitation"]=ch.groupby(["ag",pd.qcut(ch.p20,3,labels=False)]).apply(summ)
    out["choppy z quintile"]=ch.groupby(pd.qcut(ch.z,5,labels=False)).apply(summ)
    for k in ["p10","p20","p40","z"]:
        s=ch.dropna(subset=[k])
        r=stats.linregress(s[k],s.ex)
        out[f"choppy slope ex on {k}"]=pd.Series(dict(slope=r.slope,t=r.slope/r.stderr,n=len(s)))
    low=ch[ch.p20<=ch.p20.quantile(1/3)]
    out["choppy low p20 by window"]=low.groupby("w").apply(summ)
    out["choppy low p20 by coin"]=low.groupby("coin").apply(summ)
    out["choppy low p20 by year"]=low.assign(y=low.day.str[:4]).groupby("y").apply(summ)
    fa=d[(d.tr=="falling")].dropna(subset=["age","ex"])
    out["falling age bins x ag (state began in window)"]=fa.groupby(["ag",pd.cut(fa.age,[0,20,40,80,400])]).apply(summ)
    yf=fa[fa.age<=20]
    out["young falling by window"]=yf.groupby("w").apply(summ)
    return out
