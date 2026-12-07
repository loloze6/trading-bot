def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];o=b["open"];h=b["high"];l=b["low"]
            rng=(h-l); ar=rng.rolling(20).mean()
            f=pd.DataFrame(index=b.index)
            f["coin"]=coin; f["w"]=w
            f["ra"]=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")).values
            f["r1"]=c/c.shift(1)-1; f["r3"]=c/c.shift(3)-1; f["r5"]=c/c.shift(5)-1
            f["r10"]=c/c.shift(10)-1; f["r20"]=c/c.shift(20)-1
            f["lw"]=(np.minimum(o,c)-l)/ar; f["uw"]=(h-np.maximum(o,c))/ar
            f["body"]=(c-o)/ar; f["width"]=rng/ar
            f["clv"]=(c-l)/rng.replace(0,np.nan)
            f["dhi20"]=c/h.rolling(20).max()-1
            f["dlo20"]=c/l.rolling(20).min()-1
            pc=c.pct_change()
            f["vol5_20"]=pc.rolling(5).std()/pc.rolling(20).std()
            f["volu"]=b["volume"]/b["volume"].rolling(20).mean()
            ts=pd.to_datetime(b["timestamp"])
            f["wd"]=ts.dt.weekday.values
            f["yr"]=ts.dt.year.values
            f["fwd3"]=(c.shift(-3)/c-1).values
            f["grid"]=(np.arange(len(b))%3==0)
            f["day"]=ts.dt.floor("D").values
            f["red"]=(c<o).values
            f["pos"]=b["postRebalance_current_allocation"].values
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    g=d[d.grid&d.fwd3.notna()].copy()
    drift=g.groupby("coin").fwd3.mean()
    g["ex"]=g.fwd3-g.coin.map(drift)
    ra=g[g.ra]
    out={"n grid ra":len(ra),"mean ex ra":round(ra.ex.mean(),5),"mean fwd3 ra":round(ra.fwd3.mean(),5)}
    feats=["r1","r3","r5","r10","r20","lw","uw","body","width","clv","dhi20","dlo20","vol5_20","volu"]
    def tday(x):
        s=x.groupby("day").ex.sum()
        return s.mean()/s.std()*np.sqrt(len(s)) if len(s)>2 else np.nan
    res=[]
    for ft in feats:
        x=ra[[ft,"ex","day"]].dropna()
        q=pd.qcut(x[ft].rank(method="first"),5,labels=False)
        m=x.groupby(q).ex.mean()
        rho,p=stats.spearmanr(x[ft],x.ex)
        res.append([ft,len(x),rho,p]+list(m.values)+[tday(x[q==4]),tday(x[q==0])])
    out["quintiles ra"]=pd.DataFrame(res,columns=["f","n","rho","p","q1","q2","q3","q4","q5","t_q5","t_q1"]).round(4)
    rr=ra[ra.red]
    x=rr[["lw","ex","day"]].dropna()
    q=pd.qcut(x.lw.rank(method="first"),5,labels=False)
    out["red days lw quintile"]=x.groupby(q).ex.agg(["count","mean"]).round(4)
    out["weekday ra"]=ra.groupby("wd").ex.agg(["count","mean"]).round(4)
    out["by window ra"]=ra.groupby("w").ex.agg(["count","mean"]).round(4)
    out["by year ra"]=ra.groupby("yr").ex.agg(["count","mean"]).round(4)
    out["by coin ra"]=ra.groupby("coin").ex.agg(["count","mean"]).round(4)
    dd=[]
    for coin,ws in data["days"].items():
        for w,x in ws.items():
            dd.append(x.assign(coin=coin,w=w))
    dd=pd.concat(dd).dropna(subset=["book_return"])
    act=dd[dd.book_return!=0]
    out["book by coin"]=act.groupby("coin").book_return.agg(["count","mean","std"]).round(5)
    return out
