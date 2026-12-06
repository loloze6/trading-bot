def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            sd=r.rolling(30,min_periods=20).std()
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            loc=(c-b["low"])/rng
            z=r/sd
            z3=(c/c.shift(3)-1)/(sd*np.sqrt(3))
            z5=(c/c.shift(5)-1)/(sd*np.sqrt(5))
            for h in [1,2,3,5]:
                fwd=c.shift(-h)/c-1
                grid=(np.arange(len(b))%h==0)
                rows.append(pd.DataFrame({"coin":coin,"win":w,"h":h,"z":z,"z3":z3,"z5":z5,"loc":loc,"fwd":fwd,
                    "rc":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                    "grid":grid,"day":b["timestamp"].astype(str).str[:10],
                    "year":pd.to_datetime(b["timestamp"]).dt.year}))
    d=pd.concat(rows); d=d[d.grid & d.fwd.notna()]
    d=d.join(d.groupby(["coin","h"]).fwd.mean().rename("drift"),on=["coin","h"]); d["ex"]=d.fwd-d.drift
    rc=d[d.rc & d.z.notna() & d["loc"].notna()].copy()
    out={}
    def ts(x):
        x=x.dropna(); return pd.Series({"n":len(x),"mean%":x.mean()*100,"t":x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    sp={}
    for h in [1,2,3,5]:
        a=rc[rc.h==h]
        for v in ["z","z3","z5","loc"]:
            aa=a[[v,"ex"]].dropna(); r_=stats.spearmanr(aa[v],aa.ex)
            sp[(h,v)]={"n":len(aa),"rho":r_[0],"p":r_[1]}
        up=a[a.z3>0][["z3","ex"]].dropna(); r_=stats.spearmanr(up.z3,up.ex)
        sp[(h,"z3 pos only")]={"n":len(up),"rho":r_[0],"p":r_[1]}
    out["spearman all rc"]=pd.DataFrame(sp).T
    rc["z3b"]=pd.cut(rc.z3,[-99,-1,0,0.5,1,1.5,99])
    out["z3 bucket x h"]=rc.groupby(["h","z3b"]).ex.apply(ts).unstack()
    rc["ztert"]=rc.groupby("h").z.transform(lambda s: pd.qcut(s,3,labels=["lo","mid","hi"]))
    for h in [2,3]:
        a=rc[rc.h==h]
        out[f"h{h} z tercile by year"]=a.groupby(["year","ztert"]).ex.mean().unstack()*100
        out[f"h{h} z tercile by coin"]=a.groupby(["coin","ztert"]).ex.mean().unstack()*100
    m=rc[(rc.z>0.5)&(rc.z<=1.5)&(rc["loc"]>0.66)]
    out["mid z high close by h"]=m.groupby("h").ex.apply(ts).unstack()
    out["mid z high close total ret by h"]=m.groupby("h").fwd.apply(ts).unstack()
    return out
