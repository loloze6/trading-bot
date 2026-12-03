def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    for coin,ws in data["bars"].items():
        allgrid=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]
            b["fwd"]=c.shift(-H)/c-1
            b["fwd1"]=c.shift(-1)/c-1
            b["r1"]=c.pct_change()
            b["r5"]=c/c.shift(5)-1
            b["r20"]=c/c.shift(20)-1
            hi20=b["high"].rolling(20).max(); lo20=b["low"].rolling(20).min()
            b["pos20"]=(c-lo20)/(hi20-lo20)
            rng=(b["high"]-b["low"])/c
            b["rng_rel"]=rng/rng.rolling(20).mean()
            b["clv"]=(c-b["low"])/(b["high"]-b["low"])
            b["vol20"]=b["r1"].rolling(20).std()
            b["z5"]=b["r5"]/(b["vol20"]*np.sqrt(5))
            b["z1"]=b["r1"]/b["vol20"]
            b["dd60"]=c/c.rolling(60,min_periods=20).max()-1
            b["age"]=b.get("debug_info.components.stretch_age.last_history_value")
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["coin"]=coin; b["win"]=w
            g=b.iloc[::H]
            g=g[g["fwd"].notna()]
            allgrid.append(g)
        G=pd.concat(allgrid)
        G["ex"]=G["fwd"]-G["fwd"].mean()
        rows.append(G)
    G=pd.concat(rows)
    R=G[(G["regime_trend"]=="falling")&(G["regime_agitation"]=="agitated")].copy()
    out={"n_grid_regime":len(R),"coins":str(sorted(R.coin.unique())),"mean_ex_regime":R["ex"].mean(),
         "t_ex_regime":stats.ttest_1samp(R["ex"],0).statistic}
    def ct(df,x):
        d=df[[x,"ex","day"]].dropna()
        if len(d)<30: return (np.nan,np.nan,len(d))
        X=np.column_stack([np.ones(len(d)),d[x].values]); y=d["ex"].values
        beta=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@beta
        XtXi=np.linalg.inv(X.T@X); meat=np.zeros((2,2))
        for _,idx in d.groupby("day").indices.items():
            s=X[idx].T@e[idx]; meat+=np.outer(s,s)
        V=XtXi@meat@XtXi; return (beta[1],beta[1]/np.sqrt(V[1,1]),len(d))
    feats=["age","r1","r5","r20","pos20","rng_rel","clv","vol20","z5","z1","dd60"]
    res={f:ct(R,f) for f in feats}
    out["slopes_regime"]=pd.DataFrame(res,index=["slope","t_cluster","n"]).T
    for f in ["z5","r20","pos20","dd60","vol20","clv","age"]:
        d=R[[f,"ex"]].dropna()
        q=pd.qcut(d[f],4,labels=False,duplicates="drop")
        out["q_"+f]=d.groupby(q)["ex"].agg(["mean","count",lambda s:s.mean()/s.std()*np.sqrt(len(s))])
    out["by_wd"]=R.groupby("wd")["ex"].agg(["mean","count"])
    out["by_year"]=R.groupby("year")["ex"].agg(["mean","count"])
    out["by_coin"]=R.groupby("coin")["ex"].agg(["mean","count"])
    # all-bar daily next-day within regime, after big one-day moves
    A=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy(); c=b["close"]; b["r1"]=c.pct_change(); b["n1"]=c.shift(-1)/c-1
            b["vol"]=b["r1"].rolling(20).std(); b["z1"]=b["r1"]/b["vol"]
            A.append(b[(b.regime_trend=="falling")&(b.regime_agitation=="agitated")][["z1","n1"]])
    A=pd.concat(A).dropna()
    out["next1_by_z1"]=A.groupby(pd.qcut(A.z1,5,labels=False))["n1"].agg(["mean","count"])
    return out
