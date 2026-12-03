def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]; drift={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float); r=c.pct_change(); allr.append(r.dropna())
            sd=r.rolling(60,min_periods=20).std()
            rng=(b["high"]-b["low"]).astype(float)
            loc=(b["close"]-b["low"])/rng.replace(0,np.nan)
            ts=pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({"coin":coin,"w":w,"r":r,"loc":loc,"fall":-r/sd,"fc":b["forecast"].astype(float),
                "reg":(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated"),
                "f1":c.shift(-1)/c-1,"day":ts.dt.floor("D")}))
        drift[coin]=pd.concat(allr).mean()
    d=pd.concat(rows,ignore_index=True); d["x1"]=d["f1"]-d["coin"].map(drift)
    D=d[d.reg&(d.r<0)&d.x1.notna()&d.fall.notna()].copy()
    D["prod"]=D["fall"]*(1-D["loc"])
    out={}
    def ols(x,y):
        s=stats.linregress(x,y); return pd.Series({"n":len(x),"slope":s.slope,"t":s.slope/s.stderr})
    out["slopes on down days"]=pd.DataFrame({k:ols(D[k],D["x1"]) for k in ["fall","prod","fc"]}).T.assign(**{})
    out["slope on 1-loc"]=ols(1-D["loc"],D["x1"])
    # multiple regression fall and lowness
    X=np.column_stack([np.ones(len(D)),D["fall"],1-D["loc"]]); y=D["x1"].values
    beta,res,_,_=np.linalg.lstsq(X,y,rcond=None); e=y-X@beta
    s2=e@e/(len(y)-3); se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
    out["multi: const,fall,low"]=pd.DataFrame({"beta":beta,"t":beta/se},index=["const","fall","low"])
    D["lowhalf"]=D["loc"]<0.5
    out["fall slope by close half (True=low)"]=D.groupby("lowhalf").apply(lambda g: ols(g["fall"],g["x1"]))
    D["fq"]=pd.qcut(D["fall"],3,labels=False)
    out["mean x1 by fall tercile x lowhalf"]=D.groupby(["fq","lowhalf"])["x1"].agg(["count","mean"])
    out["fall slope by coin"]=D.groupby("coin").apply(lambda g: ols(g["fall"],g["x1"]))
    out["fall slope by window"]=D.groupby("w").apply(lambda g: ols(g["fall"],g["x1"]))
    # day-clustered t for top fall tercile mean
    T=D[D.fq==2]; ds=T.groupby("day")["x1"].sum()
    out["top fall tercile day-clustered t"]=float(ds.mean()/ds.std(ddof=1)*np.sqrt(len(ds))*1.0)
    out["top fall tercile days"]=len(ds)
    # non-regime down days: fall slope for contrast
    N=d[(~d.reg)&(d.r<0)&d.x1.notna()&d.fall.notna()]
    out["non-regime fall slope"]=ols(N["fall"],N["x1"])
    return out
