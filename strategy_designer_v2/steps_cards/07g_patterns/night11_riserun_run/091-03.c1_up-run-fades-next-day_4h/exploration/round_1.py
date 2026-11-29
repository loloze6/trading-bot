def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=6
    rows=[]
    daily=[]
    for coin,ws in data["bars"].items():
        g=[]
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].values.astype(float)
            r=np.r_[np.nan,c[1:]/c[:-1]-1]
            up=(r>0).astype(int); dn=(r<0).astype(int)
            nu=np.zeros(len(c),int); nd=np.zeros(len(c),int)
            for i in range(1,len(c)):
                nu[i]=nu[i-1]+1 if up[i] else 0
                nd[i]=nd[i-1]+1 if dn[i] else 0
            s=pd.Series(c)
            tr=(s/s.shift(360)-1).values*100
            ret6b=(s/s.shift(6)-1).values
            ret18b=(s/s.shift(18)-1).values
            lr=pd.Series(np.log(c)).diff()
            vol=lr.rolling(180).std()
            volrel=(vol/vol.rolling(360,min_periods=180).median()).values
            fwd=(s.shift(-H)/s-1).values
            # run gain
            rg=np.array([c[i]/c[i-nu[i]]-1 if nu[i]>0 else 0 for i in range(len(c))])
            dg=np.array([c[i]/c[i-nd[i]]-1 if nd[i]>0 else 0 for i in range(len(c))])
            ts=pd.to_datetime(b["timestamp"])
            idx=np.arange(0,len(c),H)
            for i in idx:
                if np.isnan(fwd[i]): continue
                rows.append(dict(coin=coin,w=w,nu=nu[i],nd=nd[i],rg=rg[i],dg=dg[i],tr=tr[i],r6=ret6b[i],r18=ret18b[i],
                    vr=volrel[i],fwd=fwd[i],hour=ts[i].hour,wd=ts[i].weekday(),day=ts[i].floor("D"),
                    pos=b["postRebalance_current_allocation"].iloc[i]))
    d=pd.DataFrame(rows)
    d["drift"]=d.groupby("coin")["fwd"].transform("mean")
    d["u"]=d["fwd"]-d["drift"]
    def summ(x):
        dd=x.groupby("day")["u"].sum(); n=len(dd)
        t=dd.mean()/(dd.std(ddof=1)/np.sqrt(n)) if n>2 else np.nan
        return pd.Series(dict(n=len(x),days=n,mean_u=x["u"].mean(),mean_tot=x["fwd"].mean(),t=t))
    out={}
    d["falling"]=np.where(d.tr.isna(),"na",np.where(d.tr<-10,"falling",np.where(d.tr>10,"rising","choppy")))
    d["nuc"]=d.nu.clip(upper=5); d["ndc"]=d.nd.clip(upper=5)
    out["up_run_by_trend"]=d.groupby(["falling","nuc"]).apply(summ)
    out["down_run_by_trend"]=d.groupby(["falling","ndc"]).apply(summ)
    f=d[d.falling=="falling"]
    f=f.assign(q6=pd.qcut(f.r6,5,labels=False))
    out["falling_by_r6_quint"]=f.groupby("q6").apply(summ)
    a=d.dropna(subset=["r18"]).copy(); a["q18"]=pd.qcut(a.r18,5,labels=False)
    out["all_by_r18_quint_trend"]=a.groupby(["falling","q18"]).apply(summ)
    v=d.dropna(subset=["vr"]).copy(); v["vq"]=pd.qcut(v.vr,3,labels=False); v["q6"]=pd.qcut(v.r6,3,labels=False)
    out["vol_by_r6"]=v.groupby(["vq","q6"]).apply(summ)
    out["hour"]=d.groupby("hour").apply(summ)
    out["weekday"]=d.groupby("wd").apply(summ)
    return out
