def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    coinmean={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            r=b["close"].shift(-1)/b["close"]-1
            allr.append(r.dropna())
        coinmean[coin]=pd.concat(allr).mean() if allr else np.nan
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True).copy()
            b["coin"]=coin; b["win"]=w; b["pos"]=np.arange(len(b))
            for h in (1,2,3,5):
                b[f"r{h}"]=b["close"].shift(-h)/b["close"]-1
            rows.append(b)
    df=pd.concat(rows,ignore_index=True)
    df["ts"]=pd.to_datetime(df["timestamp"])
    df["day"]=df["ts"].dt.floor("D")
    df["year"]=df["ts"].dt.year
    rng=(df["high"]-df["low"])
    df["d"]=(df["close"]-(df["high"]+df["low"])/2)/df["close"]*100
    df["loc"]=(df["close"]-df["low"])/rng.replace(0,np.nan)
    df["width"]=rng/df["close"]*100
    df["upday"]=df["close"]>df["open"]
    df["cm"]=df["coin"].map(coinmean)
    df["ca"]=(df["regime_trend"]=="choppy")&(df["regime_agitation"]=="agitated")
    df["ex1"]=df["cm"]-df["r1"]  # short excess
    def tday(s,days):
        g=pd.DataFrame({"v":s,"d":days}).dropna().groupby("d")["v"].sum()
        if len(g)<3: return np.nan
        return g.mean()/(g.std(ddof=1)/np.sqrt(len(g)))
    out={}
    sig=df[df["ca"]&(df["d"]>0)&df["r1"].notna()].copy()
    out["n_cases_ca_d_pos"]=len(sig)
    def summ(g):
        return pd.Series({"n":len(g),"mean_ex_short_%":g["ex1"].mean()*100,"t_day":tday(g["ex1"],g["day"]),"hit":(g["r1"]<0).mean()})
    sig["dq"]=pd.qcut(sig["d"],5,labels=False)
    out["by_d_quintile"]=sig.groupby("dq").apply(summ)
    sig["wq"]=pd.qcut(sig["width"],4,labels=False)
    out["by_width_quartile"]=sig.groupby("wq").apply(summ)
    sig["lq"]=pd.qcut(sig["loc"],4,labels=False,duplicates="drop")
    out["by_loc_quartile"]=sig.groupby("lq").apply(summ)
    out["by_upday"]=sig.groupby("upday").apply(summ)
    out["by_coin"]=sig.groupby("coin").apply(summ)
    out["by_window"]=sig.groupby("win").apply(summ)
    out["by_year"]=sig.groupby("year").apply(summ)
    # all closes in regime, both sides, loc quintile
    ca=df[df["ca"]&df["r1"].notna()].copy()
    ca["lq"]=pd.qcut(ca["loc"],5,labels=False,duplicates="drop")
    out["ca_all_loc_quint_next_ret"]=ca.groupby("lq").apply(lambda g: pd.Series({"n":len(g),"mean_r1_minus_cm_%":(g["r1"]-g["cm"]).mean()*100,"t":tday(g["r1"]-g["cm"],g["day"])}))
    # other regimes, d>0
    o=df[(df["d"]>0)&df["r1"].notna()&(df["regime_trend"]!="unknown")&(df["regime_agitation"]!="unknown")].copy()
    o["reg"]=o["regime_trend"]+" "+o["regime_agitation"]
    out["d_pos_by_regime"]=o.groupby("reg").apply(summ)
    # horizons, non-overlap grid
    hz=[]
    for h in (1,2,3,5):
        g=df[(df["pos"]%h==0)&df["ca"]&(df["d"]>0)&df[f"r{h}"].notna()]
        ex=g["cm"]*h-g[f"r{h}"]
        w=g["d"]
        hz.append(pd.Series({"h":h,"n":len(g),"mean_ex_short_%":ex.mean()*100,"t":tday(ex,g["day"]),"wtd_ex_%":(ex*w).sum()/w.sum()*100,"t_wtd":tday(ex*w,g["day"])}))
    out["horizons"]=pd.DataFrame(hz)
    # correlation of d with ex1 in ca
    out["spearman_d_ex1"]=float(stats.spearmanr(sig["d"],sig["ex1"]).correlation)
    return out
