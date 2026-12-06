import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    H=[1,3,5,10,20]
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
    out={}
    def summ(sub):
        res={}
        for h in H:
            x=sub[f"f{h}"].dropna()
            # short direction: flip sign
            g=sub.dropna(subset=[f"f{h}"]).groupby("day")[f"f{h}"].sum()*-1
            t=g.mean()/(g.std(ddof=1)/np.sqrt(len(g))) if len(g)>2 else np.nan
            res[f"h{h}"]=f"{-x.mean()*100:.2f}% t{t:.2f} n{len(x)}"
        return pd.Series(res)
    rc=df[df.reg=="rising calm"]
    ra=df[df.reg=="rising agitated"]
    shock=lambda d:(d.z<=-2)&(d["loc"]>=0.75)
    tab={}
    tab["rc_all"]=summ(rc)
    tab["rc_shock"]=summ(rc[shock(rc)])
    tab["rc_z<=-2"]=summ(rc[rc.z<=-2])
    tab["rc_z-2..-1"]=summ(rc[(rc.z>-2)&(rc.z<=-1)])
    tab["rc_z<=-1_lowclose"]=summ(rc[(rc.z<=-1)&(rc["loc"]>=0.75)])
    tab["rc_z<=-2_notlow"]=summ(rc[(rc.z<=-2)&(rc["loc"]<0.75)])
    tab["rc_z>=2"]=summ(rc[rc.z>=2])
    tab["ra_shock"]=summ(ra[shock(ra)])
    tab["ra_z<=-2"]=summ(ra[ra.z<=-2])
    tab["all_z<=-2"]=summ(df[df.z<=-2])
    out["short-direction unusual move by group"]=pd.DataFrame(tab).T
    s=rc[shock(rc)]
    out["rc shocks by coin"]=s.groupby("coin").agg(n=("f20","size"),short5=("f5",lambda x:-x.mean()),short20=("f20",lambda x:-x.mean()))
    out["rc shocks by year"]=s.groupby("yr").agg(n=("f20","size"),short5=("f5",lambda x:-x.mean()),short20=("f20",lambda x:-x.mean()))
    # graded: spearman of z vs fwd among rc z<=-1
    g=rc[rc.z<=-1]
    gr={}
    for h in H:
        x=g.dropna(subset=[f"f{h}"])
        rho,p=stats.spearmanr(x.z,x[f"f{h}"])
        gr[f"h{h}"]=f"rho {rho:.3f} p {p:.3f} n {len(x)}"
    out["rc z<=-1: spearman z vs fwd (positive = bigger fall -> more fall)"]=pd.Series(gr)
    # continuous all rc days grid h=5: corr z vs f5
    rc5=rc[rc.i%5==0].dropna(subset=["f5","z"])
    out["rc grid5 spearman z,f5"]=float(stats.spearmanr(rc5.z,rc5.f5)[0])
    out["rc days count"]=len(rc)
    return out
