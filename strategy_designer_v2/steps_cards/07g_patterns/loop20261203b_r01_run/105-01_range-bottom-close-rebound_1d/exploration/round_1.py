def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; h=b["high"]; l=b["low"]
            hh=h.rolling(20,min_periods=20).max(); ll=l.rolling(20,min_periods=20).min()
            b["rp"]=(c-ll)/(hh-ll)
            lr=np.log(c).diff()
            b["r1"]=c.pct_change(); b["r3p"]=c.pct_change(3); b["r10"]=c.pct_change(10)
            b["clv"]=(c-l)/(h-l)
            b["rng"]=(h-l)/c
            b["rngz"]=b["rng"]/b["rng"].rolling(20,min_periods=10).mean()
            b["volz"]=b["volume"]/b["volume"].rolling(20,min_periods=10).mean()
            b["vr"]=lr.rolling(10,min_periods=8).std()/lr.rolling(60,min_periods=40).std()
            b["dlow"]=(c/ll-1)/(lr.rolling(20,min_periods=10).std()+1e-12)
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            for H in (1,3,5):
                b[f"f{H}"]=c.shift(-H)/c-1
            b["grid3"]=(np.arange(len(b))%3)==0
            b["coin"]=coin; b["win"]=w
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["inreg"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    g=B[B.grid3]
    drift=g.groupby("coin")["f3"].mean()
    B["x3"]=B["f3"]-B["coin"].map(drift)
    G=B[B.grid3 & B.inreg & B.x3.notna()].copy()
    out={"n_cases":len(G),"n_days":G.day.nunique(),"mean_x3":G.x3.mean()}
    def qtab(col,q=5):
        d=G[[col,"x3","day"]].dropna()
        d["q"]=pd.qcut(d[col].rank(method="first"),q,labels=False)
        t=d.groupby("q").agg(lo=(col,"min"),hi=(col,"max"),n=("x3","size"),mean=("x3","mean"),sd=("x3","std"))
        t["t"]=t["mean"]/(t["sd"]/np.sqrt(t["n"]))
        # slope t clustered by day
        X=d[col].values; Y=d["x3"].values
        Xc=X-X.mean(); beta=(Xc*(Y-Y.mean())).sum()/(Xc**2).sum()
        e=Y-Y.mean()-beta*Xc
        s=pd.Series(Xc*e).groupby(d["day"].values).sum()
        se=np.sqrt((s**2).sum())/(Xc**2).sum()
        t.loc["slope_t"]=[np.nan,np.nan,len(d),beta,np.nan,beta/se]
        return t.drop(columns="sd").round(5)
    for col in ["rp","r1","r3p","r10","clv","rng","rngz","volz","vr","dlow"]:
        out["q_"+col]=qtab(col)
    out["weekday"]=G.groupby("wd")["x3"].agg(["size","mean"]).round(5)
    out["by_window"]=G.groupby("win")["x3"].agg(["size","mean"]).round(4)
    out["by_coin"]=G.groupby("coin")["x3"].agg(["size","mean"]).round(4)
    return out
