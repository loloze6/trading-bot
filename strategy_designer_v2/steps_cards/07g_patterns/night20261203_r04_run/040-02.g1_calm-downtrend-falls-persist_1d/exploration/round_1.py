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
            allf+=list(c[idx+H]/c[idx]-1)
        drift[coin]=np.nanmean(allf) if allf else np.nan
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            f=pd.DataFrame({"coin":coin,"win":w})
            f=pd.DataFrame(index=b.index)
            f["coin"]=coin; f["win"]=w
            f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            f["reg"]=b["regime_trend"].astype(str)+" "+b["regime_agitation"].astype(str)
            vol=r.rolling(20,min_periods=10).std()
            f["r1s"]=r/vol
            f["r3s"]=(c/c.shift(3)-1)/(vol*np.sqrt(3))
            f["r10s"]=(c/c.shift(10)-1)/(vol*np.sqrt(10))
            f["r20s"]=(c/c.shift(20)-1)/(vol*np.sqrt(20))
            mx=c.rolling(20,min_periods=10).max(); mn=c.rolling(20,min_periods=10).min()
            f["pos20"]=(c-mn)/(mx-mn)
            f["clv"]=(b["close"]-b["low"])/(b["high"]-b["low"])
            f["rng"]=((b["high"]-b["low"])/b["close"])/vol
            f["volr"]=b["volume"]/b["volume"].rolling(20,min_periods=10).mean()
            f["volchg"]=vol/vol.shift(10)
            f["upcnt"]=(r>0).astype(float).rolling(5).sum()
            fw=c.shift(-H)/c-1
            f["ex"]=-(fw-drift[coin])
            g=np.zeros(len(b),bool); g[np.arange(0,len(b)-H,H)]=True
            f["grid"]=g
            rows.append(f)
    D=pd.concat(rows)
    out={}
    out["regime counts grid"]=D[D.grid].groupby("reg")["ex"].agg(["count","mean"])
    F=D[(D.grid)&(D.reg=="falling calm")].dropna(subset=["ex"])
    out["n falling calm grid"]=len(F)
    res=[]
    for k in ["r1s","r3s","r10s","r20s","pos20","clv","rng","volr","volchg","upcnt"]:
        x=F.dropna(subset=[k])
        if len(x)<50: continue
        q=pd.qcut(x[k].rank(method="first"),5,labels=False)
        m=x.groupby(q)["ex"].mean()
        # day-clustered t of top minus bottom
        def dt(s):
            d=s.groupby(x.loc[s.index,"day"]).sum()
            return d.mean()/d.std()*np.sqrt(len(d)) if len(d)>2 else np.nan
        top=x[q==4]["ex"]; bot=x[q==0]["ex"]
        rho=stats.spearmanr(x[k],x["ex"])[0]
        res.append({"feat":k,"q1":m.get(0),"q2":m.get(1),"q3":m.get(2),"q4":m.get(3),"q5":m.get(4),
                    "welch_t_q5_q1":stats.ttest_ind(top,bot,equal_var=False)[0],"rho":rho,
                    "t_q1":dt(bot),"t_q5":dt(top),"n":len(x)})
    out["falling calm quintiles (ex short return)"]=pd.DataFrame(res)
    out["by weekday"]=F.groupby("wd")["ex"].agg(["count","mean",lambda s:s.mean()/s.std()*np.sqrt(len(s))])
    out["by coin"]=F.groupby("coin")["ex"].agg(["count","mean"])
    out["by window"]=F.groupby("win")["ex"].agg(["count","mean"])
    return out
