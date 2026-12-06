def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out={}
    def tday(x,col="ex"):
        m=x.groupby(x.day)[col].count(); tot=x[col].sum()/m.sum()
        dev=(x[col]-tot).groupby(x.day).sum()
        se=np.sqrt((dev**2).sum())/m.sum()
        return tot,(tot/se if se>0 else np.nan),x.day.nunique()
    for H in [1,2,10]:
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
                b["z1"]=r/v; b["z5"]=(c/c.shift(5)-1)/(v*np.sqrt(5))
                b["dhi20"]=(c/c.rolling(20).max()-1)/v
                b["dhi5"]=(c/c.rolling(5).max()-1)/v
                rng=b["high"]-b["low"]
                b["clpos"]=(c-b["low"])/rng.replace(0,np.nan)
                b["rng"]=(rng/c)/v
                b["up20"]=(c/c.shift(20)-1)/(v*np.sqrt(20))
                b["fwd"]=c.shift(-H)/c-1
                g=b.iloc[list(range(0,len(b)-H,H))]
                g=g[(g.regime_trend=="rising")&(g.regime_agitation=="calm")]
                g=g.assign(ex=g["fwd"]-cm[coin],day=pd.to_datetime(g["timestamp"]).dt.floor("D"))
                rows.append(g)
        d=pd.concat(rows)
        res=[]
        for f in ["z1","z5","dhi5","dhi20","clpos","rng","up20"]:
            x=d.dropna(subset=[f,"ex"])
            q=pd.qcut(x[f],5,labels=False,duplicates="drop")
            for k in [0,4]:
                m,t,nd=tday(x[q==k]); res.append({"f":f,"q":k,"ex":m,"t":t,"days":nd})
            sp=stats.spearmanr(x[f],x["ex"])
            res.append({"f":f,"q":"rho","ex":sp.correlation,"t":sp.pvalue,"days":len(x)})
        out[f"H{H}"]=pd.DataFrame(res)
    # book in regime: day returns
    br=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy(); b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["br"]=b["postRebalance_total_value"].pct_change()
            b["cr"]=b["close"].pct_change().shift(-1)
            b["a"]=b["postRebalance_current_allocation"]
            x=b[(b.regime_trend=="rising")&(b.regime_agitation=="calm")]
            br.append(x[["a","cr"]])
    bb=pd.concat(br).dropna()
    bb["q"]=pd.qcut(bb["a"].rank(method="first"),4,labels=False)
    out["alloc quartile vs next day coin ret"]=bb.groupby("q").agg(a=("a","mean"),cr=("cr","mean"),n=("cr","size"))
    return out
