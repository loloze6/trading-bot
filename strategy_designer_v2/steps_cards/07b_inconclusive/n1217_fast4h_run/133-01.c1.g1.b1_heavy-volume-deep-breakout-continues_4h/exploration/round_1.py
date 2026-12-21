def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        rets=[]
        for w,b in ws.items():
            c=b["close"].values
            idx=np.arange(0,len(c)-3,3)
            rets+=list(c[idx+3]/c[idx]-1)
        drift[coin]=np.mean(rets)
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; f=b["forecast"].fillna(0).values
            h=b["high"].values; l=b["low"].values; v=b["volume"].values
            n=len(b)
            rng=pd.Series(h-l).shift(1).rolling(30).mean().values
            vm=pd.Series(v).shift(1).rolling(30).mean().values
            ph=pd.Series(h).shift(1).rolling(6).max().values
            prev=np.r_[0,f[:-1]]
            for s in range(0,n-3,3):
                for t in range(s,min(s+3,n-3)):
                    if f[t]>0 and (prev[t]<=0 or f[t]-prev[t]>=2):
                        r=c[t+3]/c[t]-1
                        r1=c[t+1]/c[t]-1
                        r6=c[t+6]/c[t]-1 if t+6<n else np.nan
                        r12=c[t+12]/c[t]-1 if t+12<n else np.nan
                        rows.append(dict(coin=coin,w=w,day=str(b["timestamp"].iloc[t])[:10],
                            hour=pd.Timestamp(b["timestamp"].iloc[t]).hour,
                            ex=r-drift[coin],ex1=r1-drift[coin]/3,ex6=r6-2*drift[coin],ex12=r12-4*drift[coin],
                            f=f[t],dist=(c[t]-ph[t])/rng[t] if rng[t]>0 else np.nan,
                            vr=v[t]/vm[t] if vm[t]>0 else np.nan,
                            wick=(h[t]-c[t])/(h[t]-l[t]) if h[t]>l[t] else np.nan,
                            tr=b["regime_trend"].iloc[t],ag=b["regime_agitation"].iloc[t]))
                        break
    d=pd.DataFrame(rows)
    def st(g,col="ex"):
        g=g.dropna(subset=[col])
        dd=g.groupby("day")[col].apply(lambda x:(x-g[col].mean()).sum())
        se=np.sqrt((dd**2).sum())/len(g) if len(g)>1 else np.nan
        return pd.Series(dict(n=len(g),days=g.day.nunique(),mean_bps=g[col].mean()*1e4,t=g[col].mean()/se if se else np.nan))
    out={}
    out["all"]=pd.DataFrame({k:st(d,k) for k in ["ex1","ex","ex6","ex12"]}).T
    out["forecast_desc"]=d["f"].describe()
    out["forecast_share_eq_median"]=float((d.f==d.f.median()).mean())
    d["fq"]=pd.qcut(d.f.rank(method="first"),5,labels=False)
    out["by_forecast_q"]=d.groupby("fq").apply(st)
    d["dq"]=pd.qcut(d.dist,5,labels=False,duplicates="drop")
    out["by_dist_q"]=d.groupby("dq").apply(st)
    out["dist_q_edges"]=d.groupby("dq").dist.median()
    d["vq"]=pd.qcut(d.vr,5,labels=False,duplicates="drop")
    out["by_vol_q"]=d.groupby("vq").apply(st)
    d["kq"]=pd.qcut(d.wick,4,labels=False,duplicates="drop")
    out["by_upper_wick_q"]=d.groupby("kq").apply(st)
    out["by_coin"]=d.groupby("coin").apply(st)
    out["by_window"]=d.groupby("w").apply(st)
    out["by_trend"]=d.groupby("tr").apply(st)
    out["by_agit"]=d.groupby("ag").apply(st)
    out["by_hour"]=d.groupby("hour").apply(st)
    return out
