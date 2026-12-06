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
            for h in [1,2,3,5,10]:
                fwd=c.shift(-h)/c-1
                grid=(np.arange(len(b))%h==0)
                df=pd.DataFrame({"coin":coin,"win":w,"h":h,"z":z,"loc":loc,"fwd":fwd,
                                 "rc":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                                 "grid":grid,"day":b["timestamp"].astype(str).str[:10],
                                 "year":pd.to_datetime(b["timestamp"]).dt.year})
                rows.append(df)
    d=pd.concat(rows); d=d[d.grid & d.fwd.notna()]
    drift=d.groupby(["coin","h"]).fwd.mean().rename("drift")
    d=d.join(drift,on=["coin","h"]); d["ex"]=d.fwd-d.drift
    rc=d[d.rc & d.z.notna() & d["loc"].notna()].copy()
    rc["sig"]=rc.z.clip(lower=0)*rc["loc"]
    rc["zb"]=pd.cut(rc.z,[-99,-1,0,0.5,1,1.5,99])
    rc["lb"]=pd.cut(rc["loc"],[-0.01,0.33,0.66,1.01])
    out={}
    def tstat(x):
        x=x.dropna(); return pd.Series({"n":len(x),"mean%":x.mean()*100,"t":x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    out["by z bucket x h (excess)"]=rc.groupby(["h","zb"]).ex.apply(tstat).unstack()
    up=rc[rc.z>0]
    out["up days h2: z bucket x loc bucket mean%"]=up[up.h==2].groupby(["zb","lb"]).ex.mean().unstack()*100
    out["up days h2: count"]=up[up.h==2].groupby(["zb","lb"]).ex.size().unstack()
    res={}
    for h in [1,2,3,5,10]:
        u=up[up.h==h]; rr=stats.spearmanr(u.sig,u.ex)
        a=rc[rc.h==h]; rz=stats.spearmanr(a.z,a.ex)
        res[h]={"n_up":len(u),"rho_sig":rr[0],"p_sig":rr[1],"rho_z_all":rz[0],"p_z_all":rz[1]}
    out["spearman"]=pd.DataFrame(res).T
    u2=up[up.h==2]
    out["h2 top-sig tercile vs rest by coin"]=u2.groupby("coin").apply(lambda g: pd.Series({"n":len(g),"top%":g[g.sig>=g.sig.quantile(2/3)].ex.mean()*100,"rest%":g[g.sig<g.sig.quantile(2/3)].ex.mean()*100}))
    out["h2 by year sig>median vs drift"]=u2.groupby("year").apply(lambda g: pd.Series({"n":len(g),"hi%":g[g.sig>=u2.sig.median()].ex.mean()*100,"lo%":g[g.sig<u2.sig.median()].ex.mean()*100}))
    # big rise but weak close (upper wick)
    out["h2/h5 upper wick: z>1 & loc<0.5"]=rc[(rc.z>1)&(rc["loc"]<0.5)].groupby("h").ex.apply(tstat).unstack()
    out["h2/h5 big strong: z>1 & loc>=0.5"]=rc[(rc.z>1)&(rc["loc"]>=0.5)].groupby("h").ex.apply(tstat).unstack()
    return out
