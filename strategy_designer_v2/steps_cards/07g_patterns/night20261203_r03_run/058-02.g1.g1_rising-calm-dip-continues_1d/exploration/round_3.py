def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out={}
    def tday(x,col="ex"):
        m=x.groupby(x.day)[col].count(); tot=x[col].sum()/m.sum()
        dev=(x[col]-tot).groupby(x.day).sum()
        se=np.sqrt((dev**2).sum())/m.sum()
        return tot,(tot/se if se>0 else np.nan),x.day.nunique()
    def build(H):
        cm={}
        for coin,ws in data["bars"].items():
            a=[]
            for w,b in ws.items():
                c=b["close"].values
                for i in range(0,len(c)-H,H): a.append(c[i+H]/c[i]-1)
            cm[coin]=np.mean(a)
        rows=[]
        for coin,ws in data["bars"].items():
            for w,b in ws.items():
                b=b.reset_index(drop=True).copy(); c=b["close"]; r=c.pct_change()
                v=r.rolling(30).std()
                b["z1"]=r/v
                rng=b["high"]-b["low"]
                b["clpos"]=(c-b["low"])/rng.replace(0,np.nan)
                b["dhi20"]=(c/c.rolling(20).max()-1)/v
                b["dhi10"]=(c/c.rolling(10).max()-1)/v
                b["r10z"]=(c/c.shift(10)-1)/(v*np.sqrt(10))
                b["fwd"]=c.shift(-H)/c-1
                g=b.iloc[list(range(0,len(b)-H,H))]
                g=g[(g.regime_trend=="rising")&(g.regime_agitation=="calm")]
                g=g.assign(coin=coin,win=w,ex=g["fwd"]-cm[coin],
                           day=pd.to_datetime(g["timestamp"]).dt.floor("D"))
                rows.append(g)
        d=pd.concat(rows); d["yr"]=d.day.dt.year
        return d
    for H,f in [(2,"clpos"),(1,"z1"),(2,"z1"),(10,"dhi20"),(10,"dhi10"),(10,"r10z"),(5,"dhi20")]:
        d=build(H).dropna(subset=[f,"ex"])
        q=pd.qcut(d[f],5,labels=False,duplicates="drop")
        res=[]
        for k in sorted(q.unique()):
            m,t,nd=tday(d[q==k]); res.append({"q":k,"fmean":d[f][q==k].mean(),"ex":m,"t":t,"days":nd})
        # graded signal: short gain = -(rank-centered) * ex
        s=(d[f].rank(pct=True)-0.5)
        sign=-1 if f in ("clpos","z1") else 1
        d=d.assign(g=sign*(-s)*0+(-1)*sign*s*0)
        d["g"]=-(s if f in ("clpos","z1") else -s)*d["ex"]
        m,t,nd=tday(d,"g")
        res.append({"q":"graded short gain","fmean":np.nan,"ex":m,"t":t,"days":nd})
        for k,xx in d.groupby("yr"):
            if len(xx)>=10:
                sp=stats.spearmanr(xx[f],xx["ex"])
                res.append({"q":f"rho {k}","fmean":len(xx),"ex":sp.correlation,"t":sp.pvalue,"days":xx.day.nunique()})
        for k,xx in d.groupby("coin"):
            if len(xx)>=10:
                sp=stats.spearmanr(xx[f],xx["ex"])
                res.append({"q":f"rho {k}","fmean":len(xx),"ex":sp.correlation,"t":sp.pvalue,"days":xx.day.nunique()})
        out[f"H{H} {f}"]=pd.DataFrame(res)
    return out
