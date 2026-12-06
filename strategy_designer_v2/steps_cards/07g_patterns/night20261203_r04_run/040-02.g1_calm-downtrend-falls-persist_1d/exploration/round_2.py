def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=3
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        allf=[]
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].values
            idx=np.arange(0,len(b)-H,H)
            if len(idx): allf+=list(c[idx+H]/c[idx]-1)
        drift[coin]=np.nanmean(allf) if allf else np.nan
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float); r=c.pct_change()
            f=pd.DataFrame(index=b.index)
            f["coin"]=coin; f["win"]=w
            ts=pd.to_datetime(b["timestamp"])
            f["day"]=ts.dt.floor("D")
            f["wd"]=ts.dt.weekday
            f["yr"]=ts.dt.year
            f["reg"]=b["regime_trend"].astype(str)+" "+b["regime_agitation"].astype(str)
            vol=r.rolling(20,min_periods=10).std()
            f["r1s"]=r/vol
            f["r3s"]=(c/c.shift(3)-1)/(vol*np.sqrt(3))
            f["r10s"]=(c/c.shift(10)-1)/(vol*np.sqrt(10))
            f["r20s"]=(c/c.shift(20)-1)/(vol*np.sqrt(20))
            f["r60s"]=(c/c.shift(60)-1)/(vol*np.sqrt(60))
            mx=c.rolling(20,min_periods=10).max(); mn=c.rolling(20,min_periods=10).min()
            f["pos20"]=(c-mn)/(mx-mn)
            f["dd60"]=c/c.rolling(60,min_periods=20).max()-1
            f["clv"]=(b["close"]-b["low"])/(b["high"]-b["low"])
            f["rng"]=((b["high"]-b["low"])/b["close"])/vol
            f["volr"]=b["volume"]/b["volume"].rolling(20,min_periods=10).mean()
            f["volchg"]=vol/vol.shift(20)
            f["upcnt"]=(r>0).astype(float).rolling(5).sum()
            f["ma50gap"]=(c/c.rolling(50,min_periods=30).mean()-1)/vol
            fw=c.shift(-H)/c-1
            f["ex"]=-(fw-drift[coin])
            g=np.zeros(len(b),bool); g[np.arange(0,len(b)-H,H)]=True
            f["grid"]=g
            f["alloc"]=b["postRebalance_current_allocation"].values
            rows.append(f)
    D=pd.concat(rows,ignore_index=True)
    out={}
    out["regime counts grid (ex short)"]=D[D.grid].groupby("reg")["ex"].agg(["count","mean"])
    F=D[(D.grid)&(D.reg=="falling calm")].dropna(subset=["ex"]).copy()
    out["n falling calm grid"]=len(F)
    def dt(s,days):
        d=s.groupby(days.loc[s.index]).sum()
        return d.mean()/d.std()*np.sqrt(len(d)) if len(d)>2 else np.nan
    res=[]
    for k in ["r1s","r3s","r10s","r20s","r60s","pos20","dd60","clv","rng","volr","volchg","upcnt","ma50gap"]:
        x=F.dropna(subset=[k])
        if len(x)<50: continue
        q=pd.qcut(x[k].rank(method="first"),5,labels=False)
        m=x.groupby(q)["ex"].mean()
        top=x["ex"][q==4]; bot=x["ex"][q==0]
        res.append({"feat":k,"q1":m.get(0),"q2":m.get(1),"q3":m.get(2),"q4":m.get(3),"q5":m.get(4),
                    "welch_t_q5_q1":stats.ttest_ind(top,bot,equal_var=False)[0],
                    "rho":stats.spearmanr(x[k],x["ex"])[0],
                    "t_q1":dt(bot,x["day"]),"t_q5":dt(top,x["day"]),"n":len(x)})
    out["falling calm quintiles (ex short return, 3d)"]=pd.DataFrame(res)
    out["by weekday"]=F.groupby("wd")["ex"].agg(["count","mean"])
    out["by coin"]=F.groupby("coin")["ex"].agg(["count","mean"])
    out["by window"]=F.groupby("win")["ex"].agg(["count","mean"])
    # book: daily returns in falling calm days, largest gains/losses context
    try:
        dd=[]
        for coin,ws in data["days"].items():
            for w,d in ws.items():
                d=d.copy(); d["coin"]=coin; d["win"]=w; dd.append(d)
        DD=pd.concat(dd,ignore_index=True)
        out["book daily by window (mean bps, n)"]=DD.groupby("win")["book_return"].agg(lambda s:s.mean()*1e4).to_frame("bps").join(DD.groupby("win")["book_return"].count().rename("n"))
    except Exception as e:
        out["book err"]=str(e)
    return out
