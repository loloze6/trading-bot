import numpy as np, pandas as pd
from scipy import stats

def explore(data):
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
            dkey=pd.to_datetime(b["timestamp"]).dt.floor("D").astype("int64")
            for h in [5,7,10]:
                f=c.shift(-h)/c-1
                pos=np.arange(len(b))
                rows.append(pd.DataFrame({"coin":coin,"w":w,"h":h,"f":f,"z":z,"fc":fc,"reg":reg,
                    "grid":(pos%h==0),"yr":yr,"day":dkey,"trend":b["regime_trend"].values,
                    "agit":b["regime_agitation"].values}))
    D=pd.concat(rows,ignore_index=True)
    G=D[D.grid & D.f.notna()].copy()
    G=G.join(G.groupby(["coin","h"]).f.mean().rename("drift"),on=["coin","h"])
    G["ex"]=G.f-G.drift
    G["zc"]=G.z.clip(-4,4)
    out={}
    def clslope(g,x="zc"):
        g=g[[x,"ex","day"]].dropna()
        if len(g)<8: return pd.Series({"n":len(g)})
        X=np.c_[np.ones(len(g)),g[x].values]; y=g.ex.values
        XtX=np.linalg.inv(X.T@X); b=XtX@X.T@y; e=y-X@b
        S=np.zeros((2,2))
        for _,idx in g.groupby("day").indices.items():
            s=X[idx].T@e[idx]; S+=np.outer(s,s)
        k=g.day.nunique(); V=XtX@S@XtX*k/(k-1)
        return pd.Series({"n":len(g),"days":k,"slope%":b[1]*100,"t_cl":b[1]/np.sqrt(V[1,1])})
    R=G[G.reg].copy()
    out["cl slope ex~z rising calm"]=R.groupby("h").apply(clslope)
    out["cl slope ex~z, z>0, rising calm"]=R[R.z>0].groupby("h").apply(clslope)
    out["cl slope ex~z, z<0, rising calm"]=R[R.z<0].groupby("h").apply(clslope)
    out["cl slope by trend x agit h5"]=G[G.h==5].groupby(["trend","agit"]).apply(clslope)
    out["cl slope by trend x agit h10"]=G[G.h==10].groupby(["trend","agit"]).apply(clslope)
    out["rc h5 slope by coin"]=R[R.h==5].groupby("coin").apply(clslope)
    out["rc h5 slope by year"]=R[R.h==5].groupby("yr").apply(clslope)
    R5=R[(R.h==5)&R.z.notna()].copy()
    R5["zt"]=pd.qcut(R5.z,3,labels=["low","mid","high"])
    out["rc h5 ex by z tercile"]=R5.groupby("zt").ex.agg(["count","mean"])
    R10=R[(R.h==10)&R.z.notna()].copy()
    R10["zt"]=pd.qcut(R10.z,3,labels=["low","mid","high"])
    out["rc h10 ex by z tercile"]=R10.groupby("zt").ex.agg(["count","mean"])
    out["rc forecast slope cl"]=R[R.fc.notna()].groupby("h").apply(lambda g: clslope(g,"fc"))
    return out
