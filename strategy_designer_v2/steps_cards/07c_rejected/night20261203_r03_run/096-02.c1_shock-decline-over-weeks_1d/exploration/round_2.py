import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    H=[1,3,5,10,15,20]
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        for h in H:
            rs=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                rs+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=np.mean(rs) if rs else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            sd=r.rolling(30).std().shift(1)
            z=r/sd
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            loc=(b["high"]-c)/rng
            reg=b["regime_trend"].astype(str)+" "+b["regime_agitation"].astype(str)
            yr=pd.to_datetime(b["timestamp"]).dt.year
            for i in range(len(b)):
                d=dict(coin=coin,w=w,i=i,z=z.iloc[i],loc=loc.iloc[i],reg=reg.iloc[i],yr=yr.iloc[i],day=str(b["timestamp"].iloc[i])[:10])
                for h in H:
                    d[f"f{h}"]=(c.iloc[i+h]/c.iloc[i]-1-drift[(coin,h)]) if i+h<len(b) else np.nan
                rows.append(d)
    df=pd.DataFrame(rows)
    rc=df[df.reg=="rising calm"].copy()
    out={}
    def dedup(sub,h):
        # first case per h-grid cell per coin/window
        s=sub.dropna(subset=[f"f{h}"]).copy()
        s["cell"]=s.i//h
        return s.groupby(["coin","w","cell"]).head(1)
    def tstat(s,h):
        g=s.groupby("day")[f"f{h}"].sum()*-1
        if len(g)<3: return np.nan
        return g.mean()/(g.std(ddof=1)/np.sqrt(len(g)))
    tab={}
    groups={
      "rc_all":rc,
      "rc_down_lowclose(z<=-1,loc>=.75)":rc[(rc.z<=-1)&(rc["loc"]>=0.75)],
      "rc_z<=-1":rc[rc.z<=-1],
      "rc_z<=-1.5_lowclose":rc[(rc.z<=-1.5)&(rc["loc"]>=0.75)],
      "rc_z(-1..0)_lowclose":rc[(rc.z>-1)&(rc.z<0)&(rc["loc"]>=0.75)],
      "rc_up_z>=1":rc[rc.z>=1],
    }
    for name,sub in groups.items():
        res={}
        for h in [5,10,20]:
            s=dedup(sub,h)
            res[f"h{h}"]=f"{-s[f'f{h}'].mean()*100:.2f}% t{tstat(s,h):.2f} n{len(s)} d{s.day.nunique()}"
        tab[name]=pd.Series(res)
    out["dedup short-direction unusual move"]=pd.DataFrame(tab).T
    # where the 20d decline after rc down-lowclose lives
    s=dedup(rc[(rc.z<=-1)&(rc["loc"]>=0.75)],20)
    out["rc z<=-1 lowclose dedup20 by coin"]=s.groupby("coin").agg(n=("f20","size"),short20=("f20",lambda x:-x.mean()))
    out["... by year"]=s.groupby("yr").agg(n=("f20","size"),short20=("f20",lambda x:-x.mean()))
    out["... by window"]=s.groupby("w").agg(n=("f20","size"),short20=("f20",lambda x:-x.mean()))
    # path: short-direction moves at 1..20 for those cases (mean)
    out["... path short-dir mean by h"]=pd.Series({f"h{h}":-s[f"f{h}"].mean() for h in H})
    # median, share positive
    out["... share falling more than drift h20"]=float((s.f20<0).mean())
    out["... median short20"]=float(-s.f20.median())
    # graded: among rc days with z<0 & loc>=.5, dedup grid20, spearman of -z vs short20
    g=dedup(rc[(rc.z<0)&(rc["loc"]>=0.5)],20)
    rho,p=stats.spearmanr(-g.z,-g.f20)
    out["rc down closes lowhalf dedup20: spearman size vs short20"]=f"rho {rho:.3f} p {p:.3f} n {len(g)}"
    g["q"]=pd.qcut(-g.z,3,labels=["small","mid","large"])
    out["... by fall tercile"]=g.groupby("q").agg(n=("f20","size"),short20=("f20",lambda x:-x.mean()),short5=("f5",lambda x:-x.mean()))
    # rc_all grid baseline by coin
    b=dedup(rc,20)
    out["rc all dedup20 by coin"]=b.groupby("coin").agg(n=("f20","size"),short20=("f20",lambda x:-x.mean()))
    return out
