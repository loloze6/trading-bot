def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy()
            b["r1"]=b["close"].shift(-1)/b["close"]-1
            b["r0"]=b["close"]/b["close"].shift(1)-1
            m=b["market_return"].astype(float)
            b["mkt"]=m
            b["mz"]=m/m.abs().shift(1).rolling(30,min_periods=20).mean()
            b["cz"]=b["r0"]/b["r0"].abs().shift(1).rolling(30,min_periods=20).mean()
            b["rel"]=np.log1p(b["r0"])-m
            b["mkt5"]=m.rolling(5).sum()
            b["coin"]=coin; b["w"]=w
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["pos"]=b["postRebalance_current_allocation"]
            rows.append(b[["coin","w","day","wd","r0","r1","mkt","mz","cz","rel","mkt5","forecast","pos","regime_trend","regime_agitation"]])
    d=pd.concat(rows).dropna(subset=["r1","mz","r0"])
    drift=d.groupby("coin")["r1"].mean()
    d["x"]=d["r1"]-d["coin"].map(drift)
    def tday(g):
        s=g.groupby("day")["x"].sum()
        if len(s)<3: return pd.Series({"n":len(g),"days":len(s),"mean_bps":np.nan,"t":np.nan})
        return pd.Series({"n":len(g),"days":len(s),"mean_bps":g["x"].mean()*1e4,"t":s.mean()/(s.std()/np.sqrt(len(s)))})
    out={}
    d["mzq"]=pd.qcut(d["mz"],7,labels=False)
    out["by market z septile"]=d.groupby("mzq").apply(tday)
    d["czq"]=pd.qcut(d["cz"],7,labels=False)
    out["by coin z septile"]=d.groupby("czq").apply(tday)
    d["relq"]=pd.qcut(d["rel"],5,labels=False)
    fall=d[d["mkt"]<0]
    out["market down, by rel quintile"]=fall.groupby("relq").apply(tday)
    d["m5q"]=pd.qcut(d["mkt5"],5,labels=False)
    out["by market 5d quintile"]=d.groupby("m5q").apply(tday)
    d["reg"]=d["regime_trend"].astype(str)+" "+d["regime_agitation"].astype(str)
    out["mkt z<-1 by regime"]=d[d["mz"]<-1].groupby("reg").apply(tday)
    out["mkt z>1 by regime"]=d[d["mz"]>1].groupby("reg").apply(tday)
    out["by weekday"]=d.groupby("wd").apply(tday)
    out["by regime all"]=d.groupby("reg").apply(tday)
    out["mkt z<-1 by coin"]=d[d["mz"]<-1].groupby("coin").apply(tday)
    return out
