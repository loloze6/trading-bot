import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]; base=[]
    H=[6,18,36]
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
            for h in H:
                for i in range(0,n-h,h):
                    base.append((coin,w,h,c[i+h]/c[i]-1,inprof[i]))
            for i in range(2,n):
                if not up[i] and run[i-1]>=1:
                    k=run[i-1]
                    gain=c[i-1]/c[i-1-k]-1
                    d=dict(coin=coin,w=w,i=i,run=min(k,8),gain=gain,inprof=inprof[i],
                           day=str(b["timestamp"].iloc[i])[:10])
                    for h in H:
                        d[f"r{h}"]=c[i+h]/c[i]-1 if i+h<n else np.nan
                        d[f"g{h}"]=i//h
                    rows.append(d)
    E=pd.DataFrame(rows); B=pd.DataFrame(base,columns=["coin","w","h","r","inprof"])
    out={}
    drift={h:B[B.h==h].r.mean() for h in H}
    out["drift_by_h"]=pd.Series(drift)
    out["drift_inprof"]=B.groupby(["h","inprof"]).r.agg(["mean","count"])
    res=[]
    for h in H:
        e=E.dropna(subset=[f"r{h}"]).drop_duplicates(["coin","w",f"g{h}"])
        e=e.assign(sh=-(e[f"r{h}"]-drift[h]))
        for (p,r),g in e.groupby(["inprof","run"]):
            res.append(dict(h=h,inprof=p,run=r,n=len(g),short_unusual=g.sh.mean(),
                            t=g.sh.mean()/(g.sh.std()/np.sqrt(len(g))) if len(g)>2 else np.nan))
    out["by_run"]=pd.DataFrame(res)
    e=E.dropna(subset=["r18"]).drop_duplicates(["coin","w","g18"])
    e=e.assign(sh=-(e.r18-drift[18]))
    ip=e[e.inprof]
    out["inprof_by_coin"]=ip.groupby("coin").sh.agg(["mean","count"])
    ip=ip.assign(gq=pd.qcut(ip.gain,4,labels=False,duplicates="drop"))
    out["inprof_by_gainq"]=ip.groupby("gq").agg(n=("sh","size"),sh=("sh","mean"),gain=("gain","mean"),run=("run","mean"))
    e2=e.assign(gq=pd.qcut(e.gain,5,labels=False,duplicates="drop"))
    out["all_by_gainq_prof"]=e2.groupby(["inprof","gq"]).agg(n=("sh","size"),sh=("sh","mean"),gain=("gain","mean"))
    out["inprof_by_window"]=ip.groupby("w").sh.agg(["mean","count"])
    return out
