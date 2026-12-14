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
            d["r10"]=c/c.shift(10)-1
            rng=(h-l)/c
            d["rngx"]=rng/rng.rolling(20).mean()
            d["clv"]=(c-l)/(h-l).replace(0,np.nan)
            d["uw"]=(h-np.maximum(o,c))/(h-l).replace(0,np.nan)
            d["vratio"]=b["volume"]/b["volume"].rolling(20).mean()
            d["dist_ma20"]=c/c.rolling(20).mean()-1
            for k in [1,2,5]:
                d[f"n{k}"]=c.shift(-k)/c-1
            d["pos"]=np.arange(len(b))
            d["fa"]=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")
            d["alloc"]=b["postRebalance_current_allocation"]
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    for k in [1,2,5]:
        g=D[D["pos"]%k==0]; mu=g.groupby("coin")[f"n{k}"].mean()
        D[f"n{k}a"]=D[f"n{k}"]-D["coin"].map(mu)
    F=D[D["fa"]].copy(); F["day"]=F["ts"].dt.floor("D")
    def tday(s,days):
        x=pd.DataFrame({"x":s,"d":days}).dropna()
        if len(x)<5: return [np.nan]*4
        m=x["x"].mean(); g=(x["x"]-m).groupby(x["d"]).sum()
        se=np.sqrt((g**2).sum())/len(x)
        return [m, m/se, len(x), x["d"].nunique()]
    out={}
    res=[]
    for k in [1,2,5]:
        G=F[F["pos"]%k==0]
        res.append([k]+tday(G[f"n{k}a"],G["day"]))
        U=G[G["r1"]>0]; res.append([f"{k}up"]+tday(U[f"n{k}a"],U["day"]))
    out["fa drift-adj mean by horizon, all and up days"]=pd.DataFrame(res,columns=["h","m","t","n","days"]).round(4)
    U=F[F["r1"]>0]
    res=[]
    for f in ["r1","r10","rngx","clv","uw","vratio","dist_ma20"]:
        for k in [1,2,5]:
            G=U[U["pos"]%k==0][[f,f"n{k}a","day"]].dropna()
            if len(G)<25: continue
            G=G.assign(q=pd.qcut(G[f],3,labels=False,duplicates="drop"))
            top=G[G.q==G.q.max()]; bot=G[G.q==0]
            res.append([f,k,stats.spearmanr(G[f],G[f"n{k}a"])[0]]+tday(top[f"n{k}a"],top["day"])[:2]+tday(bot[f"n{k}a"],bot["day"])[:2]+[len(G)])
    out["up days: tercile top/bot drift-adj"]=pd.DataFrame(res,columns=["f","h","rho","top_m","top_t","bot_m","bot_t","n"]).round(4)
    # book's own days
    dd=[]
    for coin,ws in data["days"].items():
        for w,x in ws.items():
            dd.append(x.assign(coin=coin,w=w))
    DD=pd.concat(dd)
    out["book daily return by window (fa days not isolated)"]=DD.groupby("w")["book_return"].agg(["mean","count"]).round(5)
    act=F[F["alloc"].fillna(0)!=0]
    out["active bars n1a by coin"]=act.groupby("coin")["n1a"].agg(["mean","count"]).round(4)
    return out
