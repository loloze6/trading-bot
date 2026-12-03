def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=5
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]
            fwd=c.shift(-H)/c-1
            b["fwd"]=fwd
            b["r1"]=c.pct_change()
            b["r5"]=c/c.shift(5)-1
            b["r10"]=c/c.shift(10)-1
            b["r20"]=c/c.shift(20)-1
            rng=(b["high"]-b["low"])/c
            b["rng1"]=rng/rng.rolling(20).mean()-1
            b["clv"]=(c-b["low"])/(b["high"]-b["low"]).replace(0,np.nan)
            b["dhi20"]=c/b["high"].rolling(20).max()-1
            b["vol5"]=b["volume"].rolling(5).mean()/b["volume"].rolling(30).mean()-1
            up=(b["r1"]>0).astype(int)
            b["upstreak"]=up.groupby((up!=up.shift()).cumsum()).cumsum()*up
            b["exp"]=b["debug_info.components.range_widening.last_history_value"]
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            g=b.iloc[::H]
            allr+=list(g["fwd"].dropna())
            g=g[(g.regime_trend=="rising")&(g.regime_agitation=="calm")].dropna(subset=["fwd"])
            g=g.assign(coin=coin,win=w)
            rows.append(g)
        drift[coin]=np.mean(allr)
    d=pd.concat(rows)
    d["ex"]=d["fwd"]-d["coin"].map(drift)
    out={"n cases":len(d),"n days":d["day"].nunique(),"mean ex rc":d.ex.mean(),"t":stats.ttest_1samp(d.ex,0).statistic}
    feats=["r1","r5","r10","r20","rng1","clv","dhi20","vol5","upstreak","exp"]
    res=[]
    for f in feats:
        x=d[[f,"ex"]].dropna()
        if len(x)<30: continue
        rho,p=stats.spearmanr(x[f],x.ex)
        q=pd.qcut(x[f].rank(method="first"),5,labels=False)
        m=x.groupby(q).ex.mean()
        lo=x.ex[q==0];hi=x.ex[q==4]
        res.append([f,len(x),rho,p,*m.values,stats.ttest_ind(hi,lo,equal_var=False).statistic])
    out["features"]=pd.DataFrame(res,columns=["f","n","rho","p","q1","q2","q3","q4","q5","t q5-q1"]).round(4)
    out["weekday"]=d.groupby("wd").ex.agg(["mean","count",lambda s:s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["by coin"]=d.groupby("coin").ex.agg(["mean","count"]).round(4)
    out["by year"]=d.groupby("yr").ex.agg(["mean","count"]).round(4)
    # book daily
    bd=[]
    for coin,ws in data["days"].items():
        for w,x in ws.items():
            bd.append(x.assign(coin=coin,win=w))
    bd=pd.concat(bd)
    out["book by window"]=bd.groupby("win").book_return.agg(["mean","count"]).round(5)
    tr=pd.concat([t.assign(coin=c) for c,ws in data["trades"].items() for w,t in ws.items() if len(t)])
    out["trades"]=tr.groupby("coin").net_profit_loss_percent.agg(["mean","count","median"]).round(3)
    return out
