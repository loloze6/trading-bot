def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];o=b["open"];h=b["high"];l=b["low"]
            rng=(h-l); ar=rng.rolling(20).mean()
            f=pd.DataFrame({"coin":coin,"w":w})
            f["ra"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            f["r1"]=c/c.shift(1)-1; f["r3"]=c/c.shift(3)-1; f["r5"]=c/c.shift(5)-1
            f["r10"]=c/c.shift(10)-1; f["r20"]=c/c.shift(20)-1
            f["lw"]=(np.minimum(o,c)-l)/ar; f["uw"]=(h-np.maximum(o,c))/ar
            f["body"]=(c-o)/ar; f["width"]=rng/ar
            f["clv"]=(c-l)/rng.replace(0,np.nan)
            f["dhi20"]=c/h.rolling(20).max()-1
            f["dlo20"]=c/l.rolling(20).min()-1
            f["vol5_20"]=c.pct_change().rolling(5).std()/c.pct_change().rolling(20).std()
            f["volu"]=b["volume"]/b["volume"].rolling(20).mean()
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            f["fwd3"]=c.shift(-3)/c-1
            f["fwd5"]=c.shift(-5)/c-1
            f["grid"]=(np.arange(len(b))%3==0)
            f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    # drift per coin 3-bar over all windows on grid
    g=d[d.grid&d.fwd3.notna()]
    drift=g.groupby("coin").fwd3.mean()
    g=g.assign(ex=g.fwd3-g.coin.map(drift))
    ra=g[g.ra]
    out={"n grid ra":len(ra),"mean ex ra":ra.ex.mean(),"mean ex all":g.ex.mean()}
    feats=["r1","r3","r5","r10","r20","lw","uw","body","width","clv","dhi20","dlo20","vol5_20","volu"]
    res=[]
    for ft in feats:
        x=ra[[ft,"ex","day"]].dropna()
        q=pd.qcut(x[ft].rank(method="first"),5,labels=False)
        m=x.groupby(q).ex.mean()
        top=x[q==4].groupby("day").ex.sum(); 
        tt=top.mean()/top.std()*np.sqrt(len(top)) if len(top)>2 else np.nan
        rho=stats.spearmanr(x[ft],x.ex)[0]
        res.append([ft,len(x),rho]+list(m.values)+[tt])
    out["quintiles ra"]=pd.DataFrame(res,columns=["f","n","rho","q1","q2","q3","q4","q5","t_q5"]).round(4)
    out["weekday ra"]=ra.groupby("wd").ex.agg(["count","mean"]).round(4)
    out["by window ra"]=ra.groupby("w").ex.agg(["count","mean"]).round(4)
    # book: largest days
    dd=[]
    for coin,ws in data["days"].items():
        for w,x in ws.items():
            dd.append(x.assign(coin=coin,w=w))
    dd=pd.concat(dd)
    dd=dd.dropna(subset=["book_return"])
    act=dd[dd.book_return!=0]
    out["book nonzero days"]=len(act)
    out["book ret by coin"]=act.groupby("coin").book_return.agg(["count","mean","std"]).round(5)
    return out
