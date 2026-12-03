def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            vol=r1.rolling(30,min_periods=20).std()
            z=(c/c.shift(3)-1)/(vol*np.sqrt(3))
            for h in [1,3,5,10]:
                fwd=c.shift(-h)/c-1
                idx=np.arange(0,len(b),h)
                for i in idx:
                    if pd.isna(fwd.iloc[i]): continue
                    rows.append(dict(coin=coin,w=w,h=h,fwd=fwd.iloc[i],z=z.iloc[i],
                        tr=b.loc[i,"regime_trend"],ag=b.loc[i,"regime_agitation"],
                        fc=b.loc[i,"forecast"],year=pd.Timestamp(b.loc[i,"timestamp"]).year,
                        day=pd.Timestamp(b.loc[i,"timestamp"]).floor("D")))
    d=pd.DataFrame(rows)
    d["drift"]=d.groupby(["coin","h"])["fwd"].transform("mean")
    d["xs_short"]=-(d["fwd"]-d["drift"])
    d["tot_short"]=-d["fwd"]
    def tday(s,days):
        g=s.groupby(days).sum(); n=len(g)
        return s.mean()/ (np.sqrt((g**2).sum()*n/(n-1))/len(s)) if n>2 else np.nan
    out={}
    fc=d[(d.tr=="falling")&(d.ag=="calm")]
    res=[]
    for h in [1,3,5,10]:
        x=fc[fc.h==h]
        for lab,s in [("fall",x[x.z<0]),("rise",x[x.z>0]),("all",x)]:
            res.append(dict(h=h,grp=lab,n=len(s),xs_short=s.xs_short.mean(),t=tday(s.xs_short,s.day),tot_short=s.tot_short.mean()))
    out["falling calm by horizon, fall vs rise"]=pd.DataFrame(res)
    x=fc[(fc.h==3)&fc.z.notna()].copy()
    x["q"]=pd.qcut(x.z,5,labels=False)
    out["h3 falling calm by z quintile"]=x.groupby("q").agg(n=("z","size"),zmean=("z","mean"),xs_short=("xs_short","mean"),tot_short=("tot_short","mean"))
    xf=x[x.z<0]
    out["h3 fall cases by coin"]=xf.groupby("coin").agg(n=("z","size"),xs_short=("xs_short","mean"))
    out["h3 fall cases by year"]=xf.groupby("year").agg(n=("z","size"),xs_short=("xs_short","mean"))
    out["h3 fall cases by window"]=xf.groupby("w").agg(n=("z","size"),xs_short=("xs_short","mean"))
    # other regimes for comparison h3, falls
    y=d[(d.h==3)&(d.z<0)]
    out["h3 falls by regime"]=y.groupby(["tr","ag"]).agg(n=("z","size"),xs_short=("xs_short","mean"),zcorr=("z",lambda s: np.corrcoef(s,y.loc[s.index,"xs_short"])[0,1]))
    # in falling calm, z strongly negative (< -1) at h 1,5,10
    r=[]
    for h in [1,3,5,10]:
        s=fc[(fc.h==h)&(fc.z<-1)]
        r.append(dict(h=h,n=len(s),xs_short=s.xs_short.mean(),t=tday(s.xs_short,s.day)))
        s=fc[(fc.h==h)&(fc.z>1)]
        r.append(dict(h=-h,n=len(s),xs_short=s.xs_short.mean(),t=tday(s.xs_short,s.day)))
    out["falling calm strong z (h<0 = rises z>1)"]=pd.DataFrame(r)
    return out
