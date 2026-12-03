def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    coinmean={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values
            n=len(c)
            for i in range(0,n-H,H):
                allr.append(c[i+H]/c[i]-1)
        coinmean[coin]=np.mean(allr) if allr else np.nan
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]
            r=c.pct_change()
            b["r1"]=r
            b["r5"]=c/c.shift(5)-1
            b["r10"]=c/c.shift(10)-1
            b["vol30"]=r.rolling(30).std()
            b["vol5"]=r.rolling(5).std()
            b["z5"]=b["r5"]/(b["vol30"]*np.sqrt(5))
            b["z10"]=b["r10"]/(b["vol30"]*np.sqrt(10))
            b["z1"]=r/b["vol30"]
            b["dhi20"]=(c/c.rolling(20).max()-1)/b["vol30"]
            b["dlo20"]=(c/c.rolling(20).min()-1)/b["vol30"]
            b["vr"]=b["vol5"]/b["vol30"]
            rng=(b["high"]-b["low"])
            b["clpos"]=(b["close"]-b["low"])/rng.replace(0,np.nan)
            b["rng"]=(rng/b["close"])/b["vol30"]
            b["vrel"]=b["volume"]/b["volume"].rolling(20).mean()
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["fwd"]=c.shift(-H)/c-1
            b["alloc"]=b["postRebalance_current_allocation"]
            n=len(b)
            g=b.iloc[list(range(0,n-H,H))]
            g=g[(g.regime_trend=="rising")&(g.regime_agitation=="calm")]
            g=g.assign(coin=coin,win=w,ex=g["fwd"]-coinmean[coin],
                       day=pd.to_datetime(g["timestamp"]).dt.floor("D"))
            rows.append(g)
    d=pd.concat(rows)
    out={"n cases":len(d),"mean ex":d.ex.mean(),"mean fwd":d.fwd.mean()}
    def tday(x):
        s=x.groupby(x.day)["ex"].sum(); m=x.groupby(x.day)["ex"].count()
        tot=s.sum()/m.sum()
        dev=(x["ex"]-tot).groupby(x.day).sum()
        se=np.sqrt((dev**2).sum())/m.sum()
        return tot, tot/se if se>0 else np.nan, x.day.nunique()
    res=[]
    for f in ["z1","z5","z10","dhi20","dlo20","vr","clpos","rng","vrel","forecast"]:
        x=d.dropna(subset=[f,"ex"])
        try:
            q=pd.qcut(x[f],5,labels=False,duplicates="drop")
        except Exception:
            continue
        for k in sorted(q.unique()):
            xx=x[q==k]
            m,t,nd=tday(xx)
            res.append({"feat":f,"q":k,"fmean":xx[f].mean(),"ex":m,"t":t,"days":nd,"n":len(xx)})
        sp=stats.spearmanr(x[f],x["ex"])
        res.append({"feat":f,"q":"rho","fmean":np.nan,"ex":sp.correlation,"t":sp.pvalue,"days":np.nan,"n":len(x)})
    out["quintiles"]=pd.DataFrame(res)
    wdr=[]
    for k,xx in d.groupby("wd"):
        m,t,nd=tday(xx); wdr.append({"wd":k,"ex":m,"t":t,"days":nd})
    out["weekday"]=pd.DataFrame(wdr)
    yr=[]
    d["yr"]=d.day.dt.year
    for k,xx in d.groupby("yr"):
        m,t,nd=tday(xx); yr.append({"yr":k,"ex":m,"t":t,"days":nd})
    out["year"]=pd.DataFrame(yr)
    cr=[]
    for k,xx in d.groupby("coin"):
        m,t,nd=tday(xx); cr.append({"coin":k,"ex":m,"t":t,"days":nd,"fwd":xx.fwd.mean()})
    out["coin"]=pd.DataFrame(cr)
    return out
