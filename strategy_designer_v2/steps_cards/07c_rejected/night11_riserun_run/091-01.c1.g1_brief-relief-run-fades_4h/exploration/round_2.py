import numpy as np, pandas as pd

def explore(data):
    rows=[]; base=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values.astype(float); n=len(c)
            up=np.r_[False, c[1:]>c[:-1]]
            run=np.zeros(n,int)
            for i in range(1,n):
                run[i]=run[i-1]+1 if up[i] else 0
            reg=b["regime"].astype(str).values
            inprof=np.isin(reg,["mean_reversion","unknown"])
            ts=pd.to_datetime(b["timestamp"])
            for i in range(0,n-18,18):
                base.append((coin,w,c[i+18]/c[i]-1,inprof[i]))
            for i in range(2,n):
                if not up[i] and run[i-1]>=1:
                    k=run[i-1]
                    d=dict(coin=coin,w=w,i=i,g=i//18,run=k,gain=c[i-1]/c[i-1-k]-1,
                           drop=c[i]/c[i-1]-1,inprof=inprof[i],day=str(ts.iloc[i])[:10],year=ts.iloc[i].year)
                    for h in [3,6,9,12,18,24,36]:
                        d[f"r{h}"]=c[i+h]/c[i]-1 if i+h<n else np.nan
                    rows.append(d)
    E=pd.DataFrame(rows); B=pd.DataFrame(base,columns=["coin","w","r","inprof"])
    drift=B.r.mean()
    e=E.dropna(subset=["r18"]).drop_duplicates(["coin","w","g"])
    e=e.assign(sh=-(e.r18-drift))
    ip=e[e.inprof]
    def ct(g):
        dev=g.sh-g.sh.mean(); s=dev.groupby(g.day).sum(); D=len(s)
        se=np.sqrt((s**2).sum()*D/(D-1))/len(g)
        return pd.Series(dict(n=len(g),days=D,mean=g.sh.mean(),t_day=g.sh.mean()/se))
    out={}
    out["drift_all_vs_prof"]=pd.Series(dict(all=drift,prof=B[B.inprof].r.mean()))
    out["ip_rungroup"]=ip.assign(rg=np.where(ip.run<=2,"1-2",np.where(ip.run<=4,"3-4","5+"))).groupby("rg").apply(ct)
    s=ip[ip.run<=2]
    out["ip_short_by_coin"]=s.groupby("coin").apply(ct)
    out["ip_short_by_year"]=s.groupby("year").sh.agg(["mean","count"])
    out["ip_short_gainq"]=s.assign(q=pd.qcut(s.gain,3,labels=False)).groupby("q").agg(n=("sh","size"),sh=("sh","mean"),gain=("gain","mean"))
    out["ip_short_dropq"]=s.assign(q=pd.qcut(s.drop,3,labels=False)).groupby("q").agg(n=("sh","size"),sh=("sh","mean"),drop=("drop","mean"))
    hz=[]
    for h in [3,6,9,12,18,24,36]:
        x=E[E.inprof&(E.run<=2)].dropna(subset=[f"r{h}"])
        x=x.assign(gg=x.i//h).drop_duplicates(["coin","w","gg"])
        Bh=[]
        hz.append(dict(h=h,n=len(x),mean_short_raw=-x[f"r{h}"].mean(),
                       t=-x[f"r{h}"].mean()/(x[f"r{h}"].std()/np.sqrt(len(x)))))
    out["ip_short_horizons_raw"]=pd.DataFrame(hz)
    o=e[~e.inprof]
    out["outprof_rungroup"]=o.assign(rg=np.where(o.run<=2,"1-2",np.where(o.run<=4,"3-4","5+"))).groupby("rg").apply(ct)
    return out
