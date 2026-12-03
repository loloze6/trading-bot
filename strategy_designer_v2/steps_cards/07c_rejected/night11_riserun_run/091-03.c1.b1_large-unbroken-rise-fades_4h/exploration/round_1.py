def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values
            r=np.r_[np.nan,c[1:]/c[:-1]-1]
            up=r>0
            streak=np.zeros(len(c),int); start=np.full(len(c),np.nan)
            for i in range(1,len(c)):
                if up[i]:
                    streak[i]=streak[i-1]+1
            gain=np.zeros(len(c))
            for i in range(len(c)):
                if streak[i]>0: gain[i]=c[i]/c[i-streak[i]]-1
            mabs=pd.Series(np.abs(r)).rolling(180,min_periods=45).mean().values
            ret6p=np.r_[np.full(6,np.nan),c[6:]/c[:-6]-1]
            ndown6=pd.Series((r<=0).astype(float)).rolling(6).sum().values
            ts=pd.to_datetime(b["timestamp"])
            for h in (6,12,18):
                idx=np.arange(0,len(c)-h,h)
                for i in idx:
                    rows.append(dict(coin=coin,w=w,h=h,i=i,fwd=c[i+h]/c[i]-1,streak=streak[i],gain=gain[i],
                        gz=gain[i]/mabs[i] if mabs[i]>0 else np.nan,fall=(b["regime"].iloc[i]=="unknown"),
                        ret6p=ret6p[i],nd6=ndown6[i],year=ts.iloc[i].year,day=ts.iloc[i].floor("D")))
    d=pd.DataFrame(rows)
    d["drift"]=d.groupby(["coin","h"])["fwd"].transform("mean")
    d["uns"]=-(d["fwd"]-d["drift"])  # short direction unusual
    d["tots"]=-d["fwd"]
    def st(g,col="uns"):
        s=g.groupby("day")[col].apply(lambda x:(x-g[col].mean()).sum())
        nd=len(s); se=np.sqrt((s**2).sum())/len(g) if len(g)>0 else np.nan
        return pd.Series(dict(n=len(g),days=nd,mean_pct=100*g[col].mean(),t=g[col].mean()/se if se>0 else np.nan))
    out={}
    cs=d[d.streak>0].copy()
    cs["gq"]=cs.groupby(["h","fall"])["gz"].transform(lambda x:pd.qcut(x.rank(method="first"),5,labels=False))
    out["by_h_fall_gainQ"]=cs.groupby(["h","fall","gq"]).apply(st).round(3)
    cs["sl"]=cs.streak.clip(upper=5)
    out["by_h_fall_streak"]=cs[cs.fall].groupby(["h","sl"]).apply(st).round(3)
    out["falling_allcases_by_h_total"]=cs[cs.fall].groupby("h").apply(lambda g:st(g,"tots")).round(3)
    f=cs[(cs.fall)&(cs.h==18)]
    out["fall_h18_by_coin"]=f.groupby("coin").apply(st).round(3)
    out["fall_h18_by_year"]=f.groupby("year").apply(st).round(3)
    # ordinary rises: top quintile 6-bar prior return in falling, by whether unbroken
    a=d[(d.fall)&(d.ret6p>0)].copy()
    a["rq"]=a.groupby("h")["ret6p"].transform(lambda x:pd.qcut(x.rank(method="first"),3,labels=False))
    a["mixed"]=a.nd6>0
    out["fall_prior6_rise_tercile_mixed"]=a.groupby(["h","rq","mixed"]).apply(st).round(3)
    return out
