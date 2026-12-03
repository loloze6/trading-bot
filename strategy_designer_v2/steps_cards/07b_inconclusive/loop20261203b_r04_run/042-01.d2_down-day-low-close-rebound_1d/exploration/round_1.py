def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            allr.append(r.dropna())
            sd=r.rolling(60,min_periods=20).std()
            rng=(b["high"]-b["low"]).astype(float)
            loc=(b["close"]-b["low"])/rng.replace(0,np.nan)  # 0 = at low
            fall=-r/sd
            n=len(b)
            for h in [1,2,3,5]:
                fwd=c.shift(-h)/c-1
                b[f"f{h}"]=fwd
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(n),"r":r,"loc":loc,"fall":fall,
                             "fc":b["forecast"].astype(float),
                             "reg":(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated"),
                             "year":pd.to_datetime(b["timestamp"]).dt.year,
                             "f1":b["f1"],"f2":b["f2"],"f3":b["f3"],"f5":b["f5"]})
            rows.append(df)
        drift[coin]=pd.concat(allr).mean()
    d=pd.concat(rows,ignore_index=True)
    d["drift"]=d["coin"].map(drift)
    for h in [1,2,3,5]:
        d[f"x{h}"]=d[f"f{h}"]-((1+d["drift"])**h-1)
    R=d[d.reg].copy()
    R["down"]=R["r"]<0
    out={}
    def summ(g,col="x1"):
        s=g[col].dropna()
        return pd.Series({"n":len(s),"mean%":s.mean()*100,"t":s.mean()/s.std(ddof=1)*np.sqrt(len(s)) if len(s)>2 else np.nan})
    out["regime down vs up x1"]=R.groupby("down").apply(summ)
    D=R[R.down&R.f1.notna()].copy()
    D["locq"]=pd.qcut(D["loc"],5,labels=False,duplicates="drop")
    D["fallq"]=pd.qcut(D["fall"],5,labels=False,duplicates="drop")
    out["down: by close loc quintile (0=low)"]=D.groupby("locq").apply(summ)
    out["down: by fall quintile (4=largest)"]=D.groupby("fallq").apply(summ)
    D["fq"]=pd.qcut(D["fc"].rank(method="first"),5,labels=False)
    out["down: by forecast quintile"]=D.groupby("fq").apply(summ)
    out["down: by coin"]=D.groupby("coin").apply(summ)
    out["down: by window"]=D.groupby("w").apply(summ)
    out["down: by year"]=D.groupby("year").apply(summ)
    # all regime bars by close loc (incl up days)
    A=R[R.f1.notna()].copy()
    A["locq"]=pd.qcut(A["loc"],5,labels=False,duplicates="drop")
    out["all regime: by close loc quintile"]=A.groupby("locq").apply(summ)
    # non-regime down days by loc for contrast
    N=d[(~d.reg)&(d.r<0)&d.f1.notna()].copy()
    N["locq"]=pd.qcut(N["loc"],5,labels=False,duplicates="drop")
    out["non-regime down: by loc quintile"]=N.groupby("locq").apply(summ)
    # horizons non-overlapping grid
    hz=[]
    for h in [1,2,3,5]:
        G=R[R.down&(R.pos%h==0)].copy()
        G=G[G[f"x{h}"].notna()]
        sig=G["fall"]*(1-G["loc"])
        for nm,sub in [("all down",G),("top40% fall*low",G[sig>=sig.quantile(0.6)]),("bottom60%",G[sig<sig.quantile(0.6)])]:
            s=sub[f"x{h}"]
            hz.append({"h":h,"grp":nm,"n":len(s),"mean%":s.mean()*100,"t":s.mean()/s.std()*np.sqrt(len(s))})
    out["horizons"]=pd.DataFrame(hz)
    # correlation of loc and fall with x1 in down days
    out["spearman loc,x1"]=float(stats.spearmanr(D["loc"],D["x1"],nan_policy="omit")[0])
    out["spearman fall,x1"]=float(stats.spearmanr(D["fall"],D["x1"],nan_policy="omit")[0])
    return out
