def explore(data):
    import numpy as np, pandas as pd
    H=18
    rows=[]; drift={}; usual={}
    for coin,ws in data["bars"].items():
        rets=[]
        for w,b in ws.items():
            c=b["close"].values
            idx=np.arange(0,len(c)-H,H)
            rets+=list(c[idx+H]/c[idx]-1)
        drift[coin]=np.mean(rets); usual[coin]=np.std(rets)
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; n=len(c)
            up=np.r_[False,c[1:]>c[:-1]]; dn=np.r_[False,c[1:]<c[:-1]]
            run=np.zeros(n,int); r=0
            runlen=np.zeros(n,int)
            for i in range(n):
                if dn[i]: runlen[i]=r
                r=r+1 if up[i] else 0
            lr=np.r_[np.nan,np.log(c[1:]/c[:-1])]
            vol=pd.Series(lr).rolling(20).std().values
            # prior run gain
            f=b["forecast"].fillna(0).values
            seen=set()
            for i in range(n-H):
                if dn[i] and runlen[i]>=2:
                    cell=i//H
                    insig = f[i]>0
                    key=(cell,insig)
                    if key in seen: continue
                    seen.add(key)
                    ret=c[i+H]/c[i]-1
                    gain=c[i-1]/c[i-1-runlen[i]]-1
                    rows.append(dict(coin=coin,w=w,year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                        day=str(pd.Timestamp(b["timestamp"].iloc[i]).date()),insig=insig,run=runlen[i],
                        depth=-lr[i]/vol[i] if vol[i]>0 else np.nan,gain=gain,fc=f[i],
                        u=ret-drift[coin],
                        u6=c[i+6]/c[i]-1-drift[coin]/3, u36=(c[i+36]/c[i]-1-2*drift[coin]) if i+36<n else np.nan))
    d=pd.DataFrame(rows)
    def summ(g,col="u"):
        x=g[col].dropna()
        ds=g.groupby("day")[col].apply(lambda s:(s-x.mean()).sum())
        G=len(ds); se=np.sqrt((ds**2).sum()*G/(G-1))/len(x) if G>1 else np.nan
        return pd.Series(dict(n=len(x),days=G,mean=x.mean(),t=x.mean()/se))
    s=d[d.insig]; o=d[~d.insig]
    out={}
    out["insig_all"]=pd.DataFrame({"18":summ(s),"6":summ(s,"u6"),"36":summ(s,"u36")}).T
    out["outside_profile_events"]=pd.DataFrame({"18":summ(o),"6":summ(o,"u6"),"36":summ(o,"u36")}).T
    out["by_coin"]=s.groupby("coin").apply(summ)
    out["by_year"]=s.groupby("year").apply(summ)
    out["by_window"]=s.groupby("w").apply(summ)
    s=s.copy()
    s["runb"]=pd.cut(s.run,[1,2,3,4,6,30])
    out["by_run"]=s.groupby("runb").apply(summ)
    out["by_depthq"]=s.groupby(pd.qcut(s.depth,4,labels=False)).apply(summ)
    out["by_gainq"]=s.groupby(pd.qcut(s.gain,4,labels=False)).apply(summ)
    o=o.copy(); o["runb"]=pd.cut(o.run,[1,2,3,4,6,30])
    out["outside_by_run"]=o.groupby("runb").apply(summ)
    out["corr_u_run_depth_gain"]=s[["u","run","depth","gain"]].corr(method="spearman")["u"]
    return out
