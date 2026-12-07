def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=3
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]
            r=c.pct_change()
            sd=r.rolling(30).std()
            b["fwd"]=c.shift(-H)/c-1
            b["push"]=(c-c.rolling(3).min())/c.rolling(3).min()/sd
            b["r1s"]=r/sd
            b["r3s"]=(c/c.shift(3)-1)/(sd*np.sqrt(3))
            b["r10s"]=(c/c.shift(10)-1)/(sd*np.sqrt(10))
            b["r20s"]=(c/c.shift(20)-1)/(sd*np.sqrt(20))
            b["dhi20"]=(c/c.rolling(20).max()-1)/sd
            b["clv"]=(c-b["low"])/(b["high"]-b["low"])
            b["vol_rel"]=b["volume"]/b["volume"].rolling(20).mean()
            b["sd_rel"]=sd/sd.rolling(90,min_periods=30).median()
            b["rng"]=(b["high"]-b["low"])/c/sd
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            g=b.iloc[::H].copy()
            g=g[g["fwd"].notna()]
            allr.append(g["fwd"])
            g["coin"]=coin;g["win"]=w
            rows.append(g)
        m=pd.concat(allr).mean()
        for g in rows:
            if g["coin"].iloc[0]==coin: g["ex"]=g["fwd"]-m
    d=pd.concat(rows)
    ra=d[(d["regime_trend"]=="rising")&(d["regime_agitation"]=="agitated")].copy()
    out={"n_grid_RA":len(ra),"mean_ex_RA":ra["ex"].mean(),"t_RA":stats.ttest_1samp(ra["ex"],0).statistic}
    feats=["push","r1s","r3s","r10s","r20s","dhi20","clv","vol_rel","sd_rel","rng"]
    summ=[]
    for f in feats:
        x=ra[[f,"ex"]].dropna()
        rho,p=stats.spearmanr(x[f],x["ex"])
        q=pd.qcut(x[f],5,labels=False,duplicates="drop")
        gm=x.groupby(q)["ex"].agg(["mean","count"])
        top=x[q==q.max()]["ex"];bot=x[q==0]["ex"]
        summ.append([f,len(x),rho,p,gm["mean"].iloc[0],gm["mean"].iloc[-1],stats.ttest_ind(top,bot,equal_var=False).statistic])
    out["features"]=pd.DataFrame(summ,columns=["f","n","rho","p","q1_ex","q5_ex","t_q5_q1"])
    for f in ["push","r10s","r20s","dhi20","sd_rel"]:
        x=ra[[f,"ex"]].dropna();q=pd.qcut(x[f],5,labels=False,duplicates="drop")
        out["q_"+f]=x.groupby(q)["ex"].agg(["mean","count",lambda s:s.mean()/s.std()*np.sqrt(len(s))])
    out["weekday"]=ra.groupby("wd")["ex"].agg(["mean","count",lambda s:s.mean()/s.std()*np.sqrt(len(s))])
    out["by_coin"]=ra.groupby("coin")["ex"].agg(["mean","count"])
    # all regimes for context: rising agitated vs other
    out["by_regime"]=d.groupby(["regime_trend","regime_agitation"])["ex"].agg(["mean","count",lambda s:s.mean()/s.std()*np.sqrt(len(s))])
    return out
