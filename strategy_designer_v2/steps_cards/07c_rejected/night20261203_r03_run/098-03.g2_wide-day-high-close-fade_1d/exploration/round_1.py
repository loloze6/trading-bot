def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float)
            r1=c.pct_change()
            sd=r1.rolling(30,min_periods=20).std()
            rng=(h-l)
            loc=np.where(rng>0,(h-c)/rng,np.nan)
            d=pd.DataFrame({"coin":coin,"win":w,"pos":np.arange(len(b)),
                "loc":loc,"rngs":(rng/c)/sd,"rets":r1/sd,
                "rc":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                "year":pd.to_datetime(b["timestamp"]).dt.year})
            for H in [1,2,3,5,10]:
                d[f"f{H}"]=c.shift(-H)/c-1
                d[f"g{H}"]=(d["pos"]%H==0)
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    for H in [1,2,3,5,10]:
        dr=D[D[f"g{H}"]].groupby("coin")[f"f{H}"].mean()
        D[f"x{H}"]=D[f"f{H}"]-D["coin"].map(dr)
    R=D[D.rc].copy()
    R["hi"]=R["loc"]<=0.25
    R["locq"]=pd.cut(R["loc"],[-0.01,0.25,0.5,0.75,1.01],labels=["top","q2","q3","bottom"])
    def tab(sub,key):
        out=[]
        for H in [1,2,3,5,10]:
            s=sub[sub[f"g{H}"]]
            g=s.groupby(key,observed=True)[f"x{H}"]
            m=g.mean();n=g.count();t=m/(g.std()/np.sqrt(n))
            out.append(pd.DataFrame({f"m{H}%":(m*100).round(2),f"t{H}":t.round(2),f"n{H}":n}))
        return pd.concat(out,axis=1)
    res={}
    res["regime rows"]=int(len(R))
    res["by close location (all rc days)"]=tab(R,"locq")
    hi=R[R.hi].copy()
    hi["rng_t"]=pd.qcut(hi["rngs"],3,labels=["narrow","mid","wide"])
    hi["ret_t"]=pd.qcut(hi["rets"],3,labels=["small","mid","big"])
    res["high close by range tercile"]=tab(hi,"rng_t")
    res["high close by scaled return tercile"]=tab(hi,"ret_t")
    R["rets_q"]=pd.qcut(R["rets"],5,labels=False)
    res["all rc by scaled return quintile"]=tab(R,"rets_q")
    res["high close by coin"]=tab(hi,"coin")
    res["high close by year"]=tab(hi,"year")
    R["rng_q"]=pd.qcut(R["rngs"],5,labels=False)
    res["all rc by range quintile"]=tab(R,"rng_q")
    return res
