def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    H=5
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values.astype(float); lo=b["low"].values.astype(float); hi=b["high"].values.astype(float)
            n=len(c)
            if n<30: continue
            # pivots (side 2), confirmed 2 bars later
            pl=np.zeros(n,bool); ph=np.zeros(n,bool)
            for i in range(2,n-2):
                if lo[i]<=lo[i-2:i+3].min(): pl[i]=True
                if hi[i]>=hi[i-2:i+3].max(): ph[i]=True
            lr=np.log(c)
            r1=np.r_[np.nan,np.diff(lr)]
            vol20=pd.Series(r1).rolling(20).std().values
            for t in range(0,n-H,H):
                fwd=c[t+H]/c[t]-1
                past5=c[t]/c[t-5]-1 if t>=5 else np.nan
                idx=[i for i in range(max(0,t-90),t-1)]
                pls=lo[[i for i in idx if pl[i]]] if idx else np.array([])
                phs=hi[[i for i in idx if ph[i]]] if idx else np.array([])
                # support tests: pivots lows within 2% of close (below or at)
                sup=np.sum((pls<=c[t]*1.0)&(pls>=c[t]*0.98)) if len(pls) else 0
                # broken support: pivot lows between close and +6%, close 5 bars ago above them
                brk=np.sum((pls>c[t])&(pls<=c[t]*1.06)&(c[t-5]>pls)) if (len(pls) and t>=5) else 0
                res=np.sum((phs>=c[t])&(phs<=c[t]*1.02)) if len(phs) else 0
                brku=np.sum((phs<c[t])&(phs>=c[t]/1.06)&(c[t-5]<phs)) if (len(phs) and t>=5) else 0
                rows.append(dict(coin=coin,w=w,tr=b["regime_trend"].iat[t],ag=b["regime_agitation"].iat[t],
                    fwd=fwd,past5=past5,vol=vol20[t],sup=sup,brk=brk,res=res,brku=brku,
                    wd=pd.Timestamp(b["timestamp"].iat[t]).weekday(),fc=b["forecast"].iat[t]))
    d=pd.DataFrame(rows)
    drift=d["fwd"].mean()
    d["ex"]=d["fwd"]-drift
    def g(col,df=d):
        x=df.groupby(col)["ex"].agg(["count","mean","std"])
        x["t"]=x["mean"]/(x["std"]/np.sqrt(x["count"]))
        return x.round(4)
    out={}
    out["drift5"]=round(drift,5)
    out["n"]=len(d)
    out["by_regime"]=g(["tr","ag"])
    d["supc"]=d["sup"].clip(upper=4); d["brkc"]=d["brk"].clip(upper=4)
    d["resc"]=d["res"].clip(upper=4); d["brkuc"]=d["brku"].clip(upper=4)
    out["support_count"]=g("supc")
    out["support_count_falling"]=g("supc",d[d.tr=="falling"])
    out["broken_support_count"]=g("brkc")
    out["broken_support_falling"]=g("brkc",d[d.tr=="falling"])
    out["resist_count"]=g("resc")
    out["broken_resist_count"]=g("brkuc")
    d["p5q"]=pd.qcut(d["past5"],5,labels=False,duplicates="drop")
    out["past5_quint"]=g("p5q")
    out["past5_quint_by_trend"]=d.groupby(["tr","p5q"])["ex"].agg(["count","mean"]).round(4)
    d["vq"]=pd.qcut(d["vol"],4,labels=False,duplicates="drop")
    out["vol_q"]=g("vq")
    out["weekday"]=g("wd")
    out["broken_resist_by_trend"]=d.groupby(["tr","brkuc"])["ex"].agg(["count","mean"]).round(4)
    return out
