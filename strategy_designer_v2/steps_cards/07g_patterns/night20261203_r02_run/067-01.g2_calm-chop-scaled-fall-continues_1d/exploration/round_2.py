def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=7
    frames=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r1=c.pct_change()
            b["sd30"]=r1.rolling(30).std()
            b["z30"]=(c/c.shift(30)-1)/(b["sd30"]*np.sqrt(30))
            b["z14"]=(c/c.shift(14)-1)/(b["sd30"]*np.sqrt(14))
            rng=(b["high"]-b["low"]).astype(float)
            b["width"]=(rng/c)/b["sd30"]
            b["width5"]=b["width"].rolling(5).mean()
            b["hi20"]=(c/c.rolling(20).max()-1)/b["sd30"]
            b["hi60"]=(c/c.rolling(60).max()-1)/b["sd30"]
            b["lo60"]=(c/c.rolling(60).min()-1)/b["sd30"]
            ma=c.rolling(200).mean()
            b["dma"]=(c/ma-1)/b["sd30"]
            b["upday_share"]=(r1>0).rolling(14).mean()
            b["fwd"]=c.shift(-H)/c-1
            b["pos"]=np.arange(len(b))
            b["coin"]=coin; b["win"]=w
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            frames.append(b)
    A=pd.concat(frames)
    # drift per coin from offset-0 grid over all windows
    g0=A[(A.pos%H==0)].dropna(subset=["fwd"])
    drift=g0.groupby("coin")["fwd"].mean()
    A["sx"]=-(A["fwd"]-A["coin"].map(drift))
    cc=A[(A.regime_trend=="choppy")&(A.regime_agitation=="calm")].dropna(subset=["fwd"])
    out={}
    feats=["z30","z14","width","width5","hi20","hi60","lo60","dma","upday_share"]
    res=[]
    for f in feats:
        row={"feat":f}
        rhos=[]
        for off in range(H):
            d=cc[(cc.pos%H==off)].dropna(subset=[f])
            if len(d)>10:
                rhos.append(stats.spearmanr(d[f],d["sx"]).correlation)
        row["rho_mean"]=np.mean(rhos); row["rho_min"]=np.min(rhos); row["rho_max"]=np.max(rhos)
        row["n_neg"]=int(np.sum(np.array(rhos)<0))
        # offset-0 quintile spread top-bottom, Welch
        d=cc[(cc.pos%H==0)].dropna(subset=[f])
        q=pd.qcut(d[f],3,labels=False,duplicates="drop")
        a=d.loc[q==q.max(),"sx"]; bq=d.loc[q==q.min(),"sx"]
        row["hi_minus_lo"]=a.mean()-bq.mean(); row["welch_t"]=stats.ttest_ind(a,bq,equal_var=False).statistic
        row["n0"]=len(d)
        res.append(row)
    out["features"]=pd.DataFrame(res).set_index("feat")
    # by-coin and by-year stability for dma and hi60 terciles (offset 0)
    d=cc[(cc.pos%H==0)].dropna(subset=["dma"]).copy()
    d["yr"]=d["day"].dt.year
    d["t_dma"]=pd.qcut(d["dma"],3,labels=False)
    out["dma_terc_by_coin"]=d.groupby(["coin","t_dma"])["sx"].mean().unstack()
    out["dma_terc_by_year"]=d.groupby(["yr","t_dma"])["sx"].mean().unstack()
    out["dma_terc"]=d.groupby("t_dma").agg(lo=("dma","min"),hi=("dma","max"),n=("sx","size"),m=("sx","mean"))
    # overall cc short excess by year
    out["cc_by_year"]=d.groupby("yr")["sx"].agg(["size","mean"])
    return out
