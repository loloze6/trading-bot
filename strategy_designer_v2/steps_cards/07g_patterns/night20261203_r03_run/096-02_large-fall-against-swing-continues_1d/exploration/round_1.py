def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=5
    rows=[]
    allgrid=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r1=c.pct_change()
            sd30=r1.shift(1).rolling(30,min_periods=20).std()
            b["z1"]=r1/sd30
            b["ret5p"]=c/c.shift(5)-1
            b["ret10p"]=c/c.shift(10)-1
            b["ret20p"]=c/c.shift(20)-1
            b["z5"]=b["ret5p"]/(sd30*np.sqrt(5))
            b["z20"]=b["ret20p"]/(sd30*np.sqrt(20))
            rng=(b["high"]-b["low"])
            b["loc"]=(b["close"]-b["low"])/rng.replace(0,np.nan)
            b["width"]=(rng/c)/( (rng/c).shift(1).rolling(30,min_periods=20).mean())
            b["volr"]=b["volume"]/b["volume"].shift(1).rolling(30,min_periods=20).mean()
            b["dist_hi20"]=c/c.rolling(20,min_periods=10).max()-1
            b["dist_hi20z"]=b["dist_hi20"]/(sd30*np.sqrt(20))
            b["fwd"]=c.shift(-H)/c-1
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["coin"]=coin; b["win"]=w
            g=b.iloc[::H]
            allgrid.append(g)
    G=pd.concat(allgrid)
    G=G.dropna(subset=["fwd"])
    drift=G.groupby("coin")["fwd"].mean()
    G["ufwd"]=G["fwd"]-G["coin"].map(drift)
    G["short"]=-G["ufwd"]
    RC=G[(G.regime_trend=="rising")&(G.regime_agitation=="calm")]
    out={}
    out["counts"]=pd.Series({"grid_all":len(G),"grid_rc":len(RC),"rc_mean_short_unusual":RC["short"].mean(),"rc_t":stats.ttest_1samp(RC["short"],0).statistic,"usual_sd":G["fwd"].std()})
    res=[]
    for f in ["z1","z5","z20","ret10p","loc","width","volr","dist_hi20z"]:
        d=RC.dropna(subset=[f,"short"])
        rho,p=stats.spearmanr(d[f],d["short"])
        q=pd.qcut(d[f],5,labels=False,duplicates="drop")
        m=d.groupby(q)["short"].agg(["mean","count"])
        res.append({"f":f,"n":len(d),"rho":rho,"p":p,"q1":m["mean"].iloc[0],"q5":m["mean"].iloc[-1],
                    "t_q5_q1":stats.ttest_ind(d.loc[q==q.max(),"short"],d.loc[q==0,"short"],equal_var=False).statistic})
    out["features_rc"]=pd.DataFrame(res)
    out["weekday_rc"]=RC.groupby("wd")["short"].agg(["mean","count"])
    out["by_regime"]=G.groupby(["regime_trend","regime_agitation"])["short"].agg(["mean","count"])
    # all-regime same features
    res=[]
    for f in ["z1","z5","z20","width","dist_hi20z","volr"]:
        d=G.dropna(subset=[f,"short"])
        rho,p=stats.spearmanr(d[f],d["short"])
        res.append({"f":f,"n":len(d),"rho":rho,"p":p})
    out["features_all"]=pd.DataFrame(res)
    out["rc_by_coin"]=RC.groupby("coin")["short"].agg(["mean","count"])
    return out
