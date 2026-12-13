def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True).copy()
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
            d=pd.DataFrame({"coin":coin,"w":w,"ts":pd.to_datetime(b["timestamp"])})
            d["r1"]=c/c.shift(1)-1
            d["r3"]=c/c.shift(3)-1
            d["r5"]=c/c.shift(5)-1
            d["r10"]=c/c.shift(10)-1
            d["r20"]=c/c.shift(20)-1
            rng=(h-l)/c
            d["rngx"]=rng/rng.rolling(20).mean()
            d["clv"]=(c-l)/(h-l).replace(0,np.nan)
            d["body"]=(c-o)/(h-l).replace(0,np.nan)
            d["dist_hi20"]=c/h.rolling(20).max()-1
            d["dist_lo20"]=c/l.rolling(20).min()-1
            vol=c.pct_change().rolling(20).std()
            d["vol20"]=vol
            d["vratio"]=b["volume"]/b["volume"].rolling(20).mean()
            d["n1"]=c.shift(-1)/c-1
            d["n3"]=c.shift(-3)/c-1
            d["pos"]=np.arange(len(b))
            d["fa"]=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")
            d["alloc"]=b["postRebalance_current_allocation"]
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    mu1=D.groupby("coin")["n1"].mean()
    D["n1a"]=D["n1"]-D["coin"].map(mu1)
    g3=D[D["pos"]%3==0]
    mu3=g3.groupby("coin")["n3"].mean()
    D["n3a"]=D["n3"]-D["coin"].map(mu3)
    D["z1"]=D["r1"]/D["vol20"]
    F=D[D["fa"]].copy()
    F["day"]=F["ts"].dt.floor("D")
    out={}
    out["counts"]=F.groupby("coin").size()
    def tday(s,days):
        x=pd.DataFrame({"x":s,"d":days}).dropna()
        m=x["x"].mean(); g=(x["x"]-m).groupby(x["d"]).sum()
        se=np.sqrt((g**2).sum())/len(x)
        return m, m/se, len(x), x["d"].nunique()
    res=[]
    for f in ["r1","z1","r3","r5","r10","r20","rngx","clv","body","dist_hi20","dist_lo20","vol20","vratio"]:
        x=F[[f,"n1a","day"]].dropna()
        x=x.assign(q=pd.qcut(x[f],5,labels=False,duplicates="drop"))
        top=x[x.q==x.q.max()]; bot=x[x.q==0]
        mt,tt,nt,_=tday(top["n1a"],top["day"]); mb,tb,nb,_=tday(bot["n1a"],bot["day"])
        rho=stats.spearmanr(x[f],x["n1a"])[0]
        res.append([f,rho,mb,tb,mt,tt,nt])
    out["n1a by feature quintile (bot,top)"]=pd.DataFrame(res,columns=["f","spearman","bot_mean","bot_t","top_mean","top_t","n"]).round(4)
    G=F[F["pos"]%3==0]
    res=[]
    for f in ["r1","z1","r3","r5","r10","r20","rngx","clv","dist_hi20","dist_lo20","vol20","vratio"]:
        x=G[[f,"n3a","day"]].dropna()
        x=x.assign(q=pd.qcut(x[f],5,labels=False,duplicates="drop"))
        top=x[x.q==x.q.max()]; bot=x[x.q==0]
        mt,tt,nt,_=tday(top["n3a"],top["day"]); mb,tb,nb,_=tday(bot["n3a"],bot["day"])
        rho=stats.spearmanr(x[f],x["n3a"])[0]
        res.append([f,rho,mb,tb,mt,tt,nt])
    out["n3a by feature quintile grid3"]=pd.DataFrame(res,columns=["f","spearman","bot_mean","bot_t","top_mean","top_t","n"]).round(4)
    x=F[["z1","n1a","day"]].dropna(); x["q"]=pd.qcut(x["z1"],10,labels=False)
    out["n1a by z1 decile"]=x.groupby("q").agg(z=("z1","mean"),m=("n1a","mean"),n=("n1a","size")).round(4)
    F["wd"]=F["ts"].dt.weekday
    out["n1a by weekday"]=F.groupby("wd")["n1a"].agg(["mean","count",lambda s:s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["fa mean n1a all"]=pd.Series(tday(F["n1a"],F["day"]),index=["m","t","n","days"])
    out["fa by year"]=F.groupby(F["ts"].dt.year)["n1a"].agg(["mean","count"]).round(4)
    return out
