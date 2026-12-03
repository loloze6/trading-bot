def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out={}
    D=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy(); c=b["close"]
            b["n1"]=c.shift(-1)/c-1
            b["r1"]=c.pct_change(); b["r5"]=c/c.shift(5)-1; b["r10"]=c/c.shift(10)-1
            b["vol10"]=b["r1"].rolling(10,min_periods=5).std()
            b["z1"]=b["r1"]/b["vol10"]; b["z5"]=b["r5"]/(b["vol10"]*np.sqrt(5))
            b["dd30"]=c/c.rolling(30,min_periods=5).max()-1
            b["clv"]=(c-b["low"])/(b["high"]-b["low"])
            b["rng"]=(b["high"]-b["low"])/c
            b["rng_rel"]=b["rng"]/b["rng"].rolling(10,min_periods=5).mean()
            b["age"]=b.get("debug_info.components.stretch_age.last_history_value")
            b["alloc"]=b["postRebalance_current_allocation"]
            b["inreg"]=(b.regime_trend=="falling")&(b.regime_agitation=="agitated")
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["win"]=w
            D.append(b)
    B=pd.concat(D)
    allmean=B["n1"].mean()
    R=B[B.inreg].dropna(subset=["n1"]).copy()
    R["ex1"]=R["n1"]-allmean
    out["n_regime_days"]=len(R); out["windows_with_regime"]=str(sorted(R.win.unique()))
    out["coin_mean_daily_all"]=allmean
    out["regime_mean_n1"]=R["n1"].mean(); out["regime_t_n1"]=stats.ttest_1samp(R["n1"],0).statistic
    out["regime_days_by_window"]=R.groupby("win")["n1"].agg(["count","mean"])
    for f in ["age","z1","z5","r10","dd30","clv","rng_rel","vol10"]:
        d=R[[f,"ex1"]].dropna()
        if len(d)<40: continue
        q=pd.qcut(d[f],4,labels=False,duplicates="drop")
        g=d.groupby(q)["ex1"].agg(["mean","count","std"]); g["t"]=g["mean"]/g["std"]*np.sqrt(g["count"])
        r,p=stats.spearmanr(d[f],d["ex1"])
        g["spearman_all"]=r; g["p_all"]=p
        out["q1_"+f]=g[["mean","count","t","spearman_all","p_all"]]
    out["by_wd"]=R.groupby("wd")["ex1"].agg(["mean","count"])
    # book: gain from drift vs timing
    R["pg"]=R["alloc"]*R["n1"]
    out["book_gain_mean"]=R["pg"].mean(); out["drift_part"]=(R["alloc"]*allmean).mean()
    out["mean_alloc"]=R["alloc"].mean()
    # largest book days
    k=max(5,len(R)//10)
    top=R.nlargest(k,"pg"); bot=R.nsmallest(k,"pg")
    out["top_vs_bottom"]=pd.DataFrame({"top":top[["age","z1","r10","dd30","clv","rng_rel"]].mean(),
                                       "bottom":bot[["age","z1","r10","dd30","clv","rng_rel"]].mean(),
                                       "all":R[["age","z1","r10","dd30","clv","rng_rel"]].mean()})
    return out
