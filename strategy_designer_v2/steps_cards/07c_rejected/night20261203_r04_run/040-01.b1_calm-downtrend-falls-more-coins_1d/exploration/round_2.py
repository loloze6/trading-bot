def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            vol=r1.rolling(30,min_periods=20).std()
            z=(c/c.shift(3)-1)/(vol*np.sqrt(3))
            r3=c/c.shift(3)-1
            r10=c/c.shift(10)-1
            for h in [3,5]:
                fwd=c.shift(-h)/c-1
                for i in range(0,len(b),h):
                    if pd.isna(fwd.iloc[i]): continue
                    rows.append(dict(coin=coin,w=w,h=h,fwd=fwd.iloc[i],z=z.iloc[i],r3=r3.iloc[i],r10=r10.iloc[i],
                        tr=b.loc[i,"regime_trend"],ag=b.loc[i,"regime_agitation"],fc=b.loc[i,"forecast"],
                        day=pd.Timestamp(b.loc[i,"timestamp"]).floor("D")))
    d=pd.DataFrame(rows)
    d["drift"]=d.groupby(["coin","h"])["fwd"].transform("mean")
    d["xs"]=-(d["fwd"]-d["drift"])
    def tday(s,days):
        g=s.groupby(days).sum(); n=len(g)
        return s.mean()/(np.sqrt((g**2).sum()*n/(n-1))/len(s)) if n>2 else np.nan
    fc=d[(d.tr=="falling")&(d.ag=="calm")].copy()
    out={}
    res=[]
    for h in [3,5]:
        x=fc[fc.h==h]
        for lab,m in [("fc<0",x.fc<0),("fc==0",x.fc==0),("z<0",x.z<0),("z<0&fc<0",(x.z<0)&(x.fc<0)),("z<0&fc==0",(x.z<0)&(x.fc==0)),("z>=0&fc<0",(x.z>=0)&(x.fc<0)),("r10<0",x.r10<0),("r10>=0",x.r10>=0),("z<0&r10<0",(x.z<0)&(x.r10<0))]:
            s=x[m]
            res.append(dict(h=h,grp=lab,n=len(s),days=s.day.nunique(),xs=s.xs.mean(),t=tday(s.xs,s.day)))
    out["case definitions"]=pd.DataFrame(res)
    x=fc[(fc.h==3)&(fc.z<0)]
    sl=np.polyfit(-x.z,x.xs,1)[0]
    sl2=np.polyfit(-x.r3,x.xs,1)[0]
    out["h3 z<0 slope on |z| and on |r3|"]=pd.Series({"slope_absz":sl,"slope_absr3":sl2,"corr_absz":np.corrcoef(-x.z,x.xs)[0,1]})
    # leave one window out, z<0 h3
    r=[]
    for w in sorted(x.w.unique()):
        s=x[x.w!=w]; r.append(dict(left_out=w,n=len(s),xs=s.xs.mean(),t=tday(s.xs,s.day)))
    out["h3 z<0 leave one window out"]=pd.DataFrame(r)
    # 3 equal bins of |z| among falls h3 and h5
    for h in [3,5]:
        y=fc[(fc.h==h)&(fc.z<0)].copy()
        y["b"]=pd.qcut(-y.z,3,labels=["small","mid","large"])
        out[f"h{h} falls by size tercile"]=y.groupby("b").agg(n=("z","size"),absz=("z",lambda s:-s.mean()),xs=("xs","mean"))
    # book: days, regime, position
    rr=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            g=b["postRebalance_current_allocation"].astype(float)*(c.shift(-1)/c-1)
            m=(b.regime_trend=="falling")&(b.regime_agitation=="calm")
            rr.append(dict(coin=coin,w=w,gain=g[m].sum(),bars=int(m.sum())))
    out["position gain by coin (sum over regime bars)"]=pd.DataFrame(rr).groupby("coin")[["gain","bars"]].sum()
    return out
