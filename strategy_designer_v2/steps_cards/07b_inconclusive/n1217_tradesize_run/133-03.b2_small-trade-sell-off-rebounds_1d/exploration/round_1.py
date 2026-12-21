def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    h=2
    rows=[]
    for coin,wins in data["bars"].items():
        # drift on grid over all windows
        allr=[]
        for w,b in wins.items():
            c=b["close"].values
            idx=np.arange(0,len(c)-h,h)
            allr+=list(c[idx+h]/c[idx]-1)
        drift=np.mean(allr); sd=np.std(allr,ddof=1)
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; f=b["forecast"].fillna(0).values
            ts=pd.to_datetime(b["timestamp"])
            tc=b["trade_count"].values; v=b["volume"].values
            ret1=np.r_[np.nan,c[1:]/c[:-1]-1]
            n=len(c)
            for start in range(0,n,h):
                for t in range(start,min(start+h,n)):
                    prev=f[t-1] if t>0 else 0
                    if f[t]>=2 and f[t]-prev>=2 and t+h<n:
                        r=c[t+h]/c[t]-1
                        rows.append(dict(coin=coin,win=w,year=ts[t].year,day=ts[t].normalize(),
                            fc=f[t],u=r-drift,tot=r,z=(r-drift)/sd,ret1=ret1[t],
                            trend=b["regime_trend"].iloc[t],ag=b["regime_agitation"].iloc[t]))
                        break
    d=pd.DataFrame(rows)
    def summ(g):
        s=g.groupby("day")["u"].sum()
        n=len(g); m=g["u"].mean()
        t=s.sum()/np.sqrt((s**2).sum()) if len(s)>1 else np.nan
        return pd.Series(dict(n=n,days=g["day"].nunique(),mean_u=m,t_day=t,mean_tot=g["tot"].mean(),strength=g["z"].mean()))
    out={}
    out["all"]=summ(d)
    out["fc_desc"]=d["fc"].describe()
    out["fc_share_at_20"]=float((d["fc"]>=19.99).mean())
    out["fc_median"]=float(d["fc"].median())
    d["fq"]=pd.qcut(d["fc"].rank(method="first"),4,labels=["q1","q2","q3","q4"])
    out["by_fc_quartile"]=d.groupby("fq").apply(summ)
    d["fallq"]=pd.qcut(d["ret1"].rank(method="first"),4,labels=["deepest","2","3","shallow"])
    out["by_fall_quartile"]=d.groupby("fallq").apply(summ)
    out["by_coin"]=d.groupby("coin").apply(summ)
    out["by_year"]=d.groupby("year").apply(summ)
    out["by_trend"]=d.groupby("trend").apply(summ)
    out["by_ag"]=d.groupby("ag").apply(summ)
    out["by_regime"]=d.groupby(["trend","ag"]).apply(summ)
    return out
