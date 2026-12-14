def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]; coinmean={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            allr.append((b["close"].shift(-1)/b["close"]-1).dropna())
        coinmean[coin]=pd.concat(allr).mean()
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True).copy()
            b["coin"]=coin; b["win"]=w
            b["r1"]=b["close"].shift(-1)/b["close"]-1
            rows.append(b)
    df=pd.concat(rows,ignore_index=True)
    df["ts"]=pd.to_datetime(df["timestamp"]); df["day"]=df["ts"].dt.floor("D"); df["year"]=df["ts"].dt.year
    rng=(df["high"]-df["low"]).replace(0,np.nan)
    df["d"]=(df["close"]-(df["high"]+df["low"])/2)/df["close"]*100
    df["loc"]=(df["close"]-df["low"])/rng
    df["width"]=rng/df["close"]*100
    df["cm"]=df["coin"].map(coinmean)
    df["ca"]=(df["regime_trend"]=="choppy")&(df["regime_agitation"]=="agitated")
    df["ex1"]=df["cm"]-df["r1"]
    def tday(s,days):
        g=pd.DataFrame({"v":s,"d":days}).dropna().groupby("d")["v"].sum()
        if len(g)<3: return np.nan
        return g.mean()/(g.std(ddof=1)/np.sqrt(len(g)))
    out={}
    sig=df[df["ca"]&(df["forecast"]<0)&df["r1"].notna()].copy()
    w=-sig["forecast"]/10
    out["main_measure_explore"]=pd.Series({"n":len(sig),"mean_wtd_%":(w*sig["ex1"]).mean()*100,"t":tday(w*sig["ex1"],sig["day"])})
    sig["fq"]=pd.qcut(-sig["forecast"],5,labels=False,duplicates="drop")
    out["by_forecast_quintile"]=sig.groupby("fq").apply(lambda g: pd.Series({"n":len(g),"ex_%":g["ex1"].mean()*100,"t":tday(g["ex1"],g["day"]),"mean_loc":g["loc"].mean(),"mean_d":g["d"].mean()}))
    out["spearman_forecast_ex1"]=float(stats.spearmanr(-sig["forecast"],sig["ex1"]).correlation)
    # graded loc-based short: weight (loc-0.5) for loc>0.5
    s2=df[df["ca"]&(df["loc"]>0.5)&df["r1"].notna()].copy()
    ww=(s2["loc"]-0.5)*2
    out["loc_weighted_short"]=pd.Series({"n":len(s2),"wtd_ex_%":(ww*s2["ex1"]).sum()/ww.sum()*100,"t":tday(ww*s2["ex1"],s2["day"])})
    # top quintile of d among d>0 by coin/year
    s3=df[df["ca"]&(df["d"]>0)&df["r1"].notna()].copy()
    cut=s3["d"].quantile(0.8)
    top=s3[s3["d"]>=cut]
    out["top_d_by_coin"]=top.groupby("coin").apply(lambda g: pd.Series({"n":len(g),"ex_%":g["ex1"].mean()*100}))
    out["top_d_by_year"]=top.groupby("year").apply(lambda g: pd.Series({"n":len(g),"ex_%":g["ex1"].mean()*100}))
    # full graded: all ca closes, regress r1-cm on loc
    a=df[df["ca"]&df["r1"].notna()&df["loc"].notna()]
    sl=stats.linregress(a["loc"],a["r1"]-a["cm"])
    out["ca_r1_on_loc"]=pd.Series({"n":len(a),"slope_%":sl.slope*100,"t":sl.slope/sl.stderr})
    # count ca coin-days per coin
    out["ca_days_per_coin"]=df[df["ca"]].groupby("coin").size()
    return out
