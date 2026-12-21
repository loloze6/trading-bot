def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            sd=r.rolling(20,min_periods=15).std()
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            d=pd.DataFrame({"coin":coin,"w":w,"r":r,"z":r/sd,
                "clv":(c-b["low"])/rng,
                "n1":c.shift(-1)/c-1,"n2":c.shift(-2)/c-1,"n3":c.shift(-3)/c-1,
                "reg":b["regime_trend"].astype(str)+" "+b["regime_agitation"].astype(str),
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "alloc":b["postRebalance_current_allocation"],
                "pos":np.arange(len(b))})
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    drift=D.groupby("coin")["n1"].mean()
    D["u1"]=D["n1"]-D["coin"].map(drift)
    sd1=D.groupby("coin")["n1"].std()
    D["s1"]=D["u1"]/D["coin"].map(sd1)
    D["zb"]=pd.cut(D["z"],[-99,-2,-1.5,-1,-0.5,0,0.5,1,1.5,2,99])
    def agg(g,col="u1"):
        x=g[col].dropna()
        return pd.Series({"n":len(x),"mean%":x.mean()*100,"t":x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    out={}
    out["by regime x zbin (u1)"]=D.groupby(["reg","zb"]).apply(agg).query("n>=15").round(3).iloc[:40]
    ca=D[D.reg=="choppy agitated"]
    out["choppy agitated zbin"]=ca.groupby("zb").apply(agg).round(3)
    ch=D[D.reg.str.startswith("choppy")]
    big=ch[ch.z<-1]
    big=big.assign(clvb=pd.cut(big.clv,[-0.01,0.33,0.66,1.01]))
    out["choppy z<-1 by clv"]=big.groupby("clvb").apply(agg).round(3)
    up=D[D.z>1.5]
    out["z>1.5 by regime"]=up.groupby("reg").apply(agg).round(3)
    out["all by weekday"]=D.groupby("wd").apply(agg).round(3)
    out["choppy agit by weekday"]=ca.groupby("wd").apply(agg).round(3)
    out["by regime all"]=D.groupby("reg").apply(agg).round(3)
    # 3-day non-overlapping after falls in choppy
    g=D[D.pos%3==0].copy(); g["u3"]=g["n3"]-g["coin"].map(D.groupby("coin")["n3"].mean())
    out["3d grid z<-1 by regime"]=g[g.z<-1].groupby("reg").apply(lambda x:agg(x,"u3")).round(3)
    return out
