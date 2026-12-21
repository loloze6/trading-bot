def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            s20=r.rolling(20,min_periods=15).std()
            rng=(b["high"]-b["low"])/c.shift(1)
            d=pd.DataFrame({"coin":coin,"w":w,"ts":pd.to_datetime(b["timestamp"]),"r":r,"z":r/s20,
                "nxt":c.shift(-1)/c-1,"n3":c.shift(-3)/c-1,"tr":b["regime_trend"],"ag":b["regime_agitation"],
                "pos":b["postRebalance_current_allocation"],"vol":b["volume"].astype(float),
                "vz":b["volume"].astype(float)/b["volume"].astype(float).rolling(20,min_periods=15).mean(),
                "closepos":(b["close"]-b["low"])/(b["high"]-b["low"]).replace(0,np.nan),
                "s20":s20})
            rows.append(d)
    D=pd.concat(rows)
    drift=D.groupby("coin")["r"].mean()
    D["ex"]=D["nxt"]-D["coin"].map(drift)
    D["day"]=D["ts"].dt.floor("D")
    D=D.dropna(subset=["ex","z"])
    def tday(g):
        s=g.groupby("day")["ex"].sum(); n=g["ex"].count()
        if len(s)<3: return pd.Series({"n":n,"mean_bps":np.nan,"t":np.nan})
        m=s.sum()/n; se=s.std()*np.sqrt(len(s))/n
        return pd.Series({"n":n,"days":len(s),"mean_bps":m*1e4,"t":m/se})
    out={}
    D["zb"]=pd.cut(D["z"],[-99,-3,-2,-1.5,-1,-0.5,0,0.5,1,1.5,2,3,99])
    out["z_bin_all"]=D.groupby("zb",observed=True).apply(tday)
    out["z_bin_agitated"]=D[D.ag=="agitated"].groupby("zb",observed=True).apply(tday)
    out["z_bin_calm"]=D[D.ag=="calm"].groupby("zb",observed=True).apply(tday)
    D["reg"]=D["tr"].astype(str)+"_"+D["ag"].astype(str)
    D["big"]=np.where(D.z<=-1.5,"bigdown",np.where(D.z>=1.5,"bigup","mid"))
    out["reg_big"]=D.groupby(["reg","big"]).apply(tday)
    out["weekday"]=D.groupby(D.ts.dt.dayofweek).apply(tday)
    D["s20q"]=D.groupby("coin")["s20"].transform(lambda x: pd.qcut(x,5,labels=False,duplicates="drop"))
    out["vol_quint"]=D.groupby("s20q").apply(tday)
    D["cp"]=pd.cut(D["closepos"],[0,0.2,0.4,0.6,0.8,1.0],include_lowest=True)
    out["closepos_bigdown"]=D[D.z<=-1.5].groupby("cp",observed=True).apply(tday)
    out["closepos_all"]=D.groupby("cp",observed=True).apply(tday)
    D["vq"]=pd.cut(D["vz"],[0,0.7,1,1.5,2.5,99])
    out["volz_bigdown"]=D[D.z<=-1.5].groupby("vq",observed=True).apply(tday)
    return out
