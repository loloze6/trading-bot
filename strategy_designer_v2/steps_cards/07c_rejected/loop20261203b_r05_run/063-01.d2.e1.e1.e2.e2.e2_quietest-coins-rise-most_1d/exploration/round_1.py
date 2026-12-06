import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H=[1,3,5,10]
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r=c.pct_change()
            vol=r.rolling(30).std().shift(1)
            z=r/vol
            fc=b["forecast"].astype(float)
            reg=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            yr=pd.to_datetime(b["timestamp"]).dt.year
            for h in H:
                f=c.shift(-h)/c-1
                pos=np.arange(len(b))
                d=pd.DataFrame({"coin":coin,"w":w,"h":h,"f":f,"z":z,"fc":fc,"reg":reg,
                                "grid":(pos%h==0),"yr":yr,"agit":b["regime_agitation"].values})
                rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    G=D[D.grid & D.f.notna()].copy()
    drift=G.groupby(["coin","h"]).f.mean().rename("drift")
    G=G.join(drift,on=["coin","h"])
    G["ex"]=G.f-G.drift
    R=G[G.reg & G.z.notna()].copy()
    out={}
    def tstat(x):
        x=x.dropna()
        return pd.Series({"n":len(x),"mean%":x.mean()*100,
                          "t":x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    R["zb"]=pd.cut(R.z,[-np.inf,-2,-1,0,1,2,np.inf])
    out["ex by z bucket x h (rising calm)"]=R.groupby(["h","zb"]).ex.apply(tstat).unstack()
    sl={}
    for h,g in R.groupby("h"):
        s=stats.linregress(g.z.clip(-4,4),g.ex)
        gp=g[g.z>0]; s2=stats.linregress(gp.z.clip(0,4),gp.ex)
        sl[h]={"slope%perz":s.slope*100,"t":s.slope/s.stderr,"n":len(g),
               "slope_up%":s2.slope*100,"t_up":s2.slope/s2.stderr,"n_up":len(gp)}
    out["slope ex on z (rising calm)"]=pd.DataFrame(sl).T
    sl2={}
    for (h,a),g in G[G.z.notna()].groupby(["h","agit"]):
        s=stats.linregress(g.z.clip(-4,4),g.ex)
        sl2[f"{h}_{a}"]={"slope%perz":s.slope*100,"t":s.slope/s.stderr,"n":len(g)}
    out["slope ex on z by agitation (all trends)"]=pd.DataFrame(sl2).T
    F=R[R.fc.notna()&(R.fc!=0)].copy()
    F["fq"]=F.groupby("h").fc.transform(lambda x: pd.qcut(x,4,labels=False,duplicates="drop"))
    out["ex by forecast quartile x h"]=F.groupby(["h","fq"]).ex.apply(tstat).unstack()
    out["ex regime by coin h10"]=R[R.h==10].groupby("coin").ex.apply(tstat).unstack()
    out["ex regime by year h10"]=R[R.h==10].groupby("yr").ex.apply(tstat).unstack()
    out["raw f regime by h"]=R.groupby("h").f.apply(tstat).unstack()
    return out
