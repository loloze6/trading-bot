def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    H=5
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]
            b["fwd"]=c.shift(-H)/c-1
            b["r1"]=c/c.shift(1)-1
            b["r5"]=c/c.shift(5)-1
            b["r10"]=c/c.shift(10)-1
            b["r20"]=c/c.shift(20)-1
            hi20=b["high"].rolling(20).max(); lo20=b["low"].rolling(20).min()
            b["pos20"]=(c-lo20)/(hi20-lo20)
            b["rng"]=(b["high"]-b["low"])/c
            b["rngrel"]=b["rng"]/b["rng"].rolling(20).mean()
            b["volrel"]=b["volume"]/b["volume"].rolling(20).mean()
            b["clv"]=(c-b["low"])/(b["high"]-b["low"])
            b["vwapraw"]=b.get("debug_info.components.vwap_near.last_history_value")
            b["alloc"]=b["postRebalance_current_allocation"]
            b["fc"]=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            g=b.iloc[::H]
            g=g[g["fc"]&g["fwd"].notna()].copy()
            g["coin"]=coin; g["w"]=w; g["day"]=pd.to_datetime(g["timestamp"]).dt.floor("D")
            rows.append(g)
    d=pd.concat(rows)
    # drift per coin over all windows (all bars grid)
    allg=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            c=b["close"].reset_index(drop=True)
            f=(c.shift(-H)/c-1).iloc[::H].dropna()
            allg.append(pd.DataFrame({"coin":coin,"f":f}))
    drift=pd.concat(allg).groupby("coin")["f"].mean()
    d["ex_short"]=-(d["fwd"]-d["coin"].map(drift))
    d["tot_short"]=-d["fwd"]
    out={}
    out["n_cases"]=len(d); out["days"]=d["day"].nunique()
    out["mean_ex_short"]=d["ex_short"].mean(); out["mean_tot_short"]=d["tot_short"].mean()
    out["by_coin"]=d.groupby("coin")[["ex_short","tot_short"]].agg(["mean","count"])
    def qt(col):
        x=d.dropna(subset=[col]).copy()
        x["q"]=pd.qcut(x[col],5,labels=False,duplicates="drop")
        r=x.groupby("q").agg(lo=(col,"min"),hi=(col,"max"),ex=("ex_short","mean"),n=("ex_short","size"))
        r["t"]=x.groupby("q")["ex_short"].apply(lambda s: s.mean()/(s.std()/np.sqrt(len(s))))
        return r
    for col in ["r1","r5","r10","r20","pos20","rngrel","volrel","clv","vwapraw"]:
        out["q_"+col]=qt(col)
    out["by_wd"]=d.groupby("wd")["ex_short"].agg(["mean","count"])
    out["by_yr"]=d.groupby("yr")["ex_short"].agg(["mean","count"])
    # spearman correlations
    sp={}
    for col in ["r1","r5","r10","r20","pos20","rngrel","volrel","clv","vwapraw"]:
        x=d.dropna(subset=[col]); r,p=stats.spearmanr(x[col],x["ex_short"]); sp[col]=(r,p,len(x))
    out["spearman"]=pd.DataFrame(sp,index=["rho","p","n"]).T
    return out
