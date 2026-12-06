def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); r=c.pct_change()
            hh=b["high"].astype(float).rolling(20,min_periods=20).max()
            sd=r.rolling(20,min_periods=20).std()
            depth=(c-hh)/hh/sd
            z=(depth-depth.rolling(60,min_periods=20).mean())/depth.rolling(60,min_periods=20).std()
            for h in [5,10]:
                fr=c.shift(-h)/c-1
                d=pd.DataFrame({"coin":coin,"w":w,"h":h,"grid":np.arange(len(b))%h==0,
                    "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),"fr":fr,"depth":depth,"z":z,
                    "up":r>0,"rt":b["regime_trend"],"ra":b["regime_agitation"],
                    "fc":pd.to_numeric(b["forecast"],errors="coerce")})
                rows.append(d)
    A=pd.concat(rows); A=A[A.grid&A.fr.notna()]
    A=A.join(A.groupby(["coin","h"]).fr.mean().rename("drift"),on=["coin","h"])
    A["ex"]=-(A.fr-A.drift)
    R=A[(A.rt=="choppy")&(A.ra=="calm")&A.depth.notna()&A.z.notna()].copy()
    R["dneg"]=-R.depth; R["zneg"]=-R.z.clip(upper=0)
    out={}
    def cl(g,x):
        g=g[[x,"ex","day"]].dropna()
        X=np.c_[np.ones(len(g)),g[x].values]; y=g.ex.values
        if len(g)<8: return (len(g),np.nan,np.nan)
        b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b
        XtXi=np.linalg.inv(X.T@X)
        S=np.zeros((2,2))
        for _,idx in g.groupby("day").indices.items():
            s=(X[idx]*e[idx,None]).sum(0); S+=np.outer(s,s)
        G=g.day.nunique(); n=len(g)
        V=XtXi@S@XtXi*G/(G-1)*(n-1)/(n-2)
        return (n,b[1],b[1]/np.sqrt(V[1,1]))
    res=[]
    for h in [5,10]:
        for upf in ["all","up"]:
            g=R[R.h==h] if upf=="all" else R[(R.h==h)&R.up]
            for x in ["dneg","zneg"]:
                n,s,t=cl(g,x); res.append({"h":h,"days":upf,"x":x,"n":n,"slope_bp":s*1e4,"t_cl":t})
    out["raw_vs_std"]=pd.DataFrame(res)
    out["corr_depth_z_h10"]=float(R[R.h==10][["dneg","zneg"]].corr().iloc[0,1])
    R10=R[R.h==10].copy()
    R10["zq"]=pd.qcut(R10.zneg.rank(method="first"),3,labels=False)
    out["h10_by_zneg_tercile"]=R10.groupby("zq").ex.agg(["count","mean"])
    return out
