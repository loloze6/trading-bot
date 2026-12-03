def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=5
    rows=[]
    for coin,ws in data["bars"].items():
        allg=[]
        frames=[]
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            c=b["close"]
            r=c.pct_change()
            sd=r.rolling(30,min_periods=20).std()
            b["s7"]=(c/c.shift(7)-1)/(sd*np.sqrt(7))
            b["s3"]=(c/c.shift(3)-1)/(sd*np.sqrt(3))
            b["s1"]=r/sd
            b["s20"]=(c/c.shift(20)-1)/(sd*np.sqrt(20))
            b["dist50"]=(c/c.rolling(50,min_periods=40).mean()-1)/sd
            hi=b["high"].rolling(20,min_periods=15).max(); lo=b["low"].rolling(20,min_periods=15).min()
            b["rangepos"]=(c-lo)/(hi-lo)
            b["clv"]=(c-b["low"])/(b["high"]-b["low"])
            b["vrel"]=np.log(b["volume"]/b["volume"].rolling(20,min_periods=15).mean())
            b["volchg"]=np.log(sd/sd.shift(20))
            b["sd"]=sd
            fc=b["regime_trend"].eq("falling")&b["regime_agitation"].eq("calm")
            run=fc.groupby((fc!=fc.shift()).cumsum()).cumcount()+1
            b["age"]=np.where(fc,run,np.nan)
            b["fc"]=fc
            b["fwd"]=c.shift(-H)/c-1
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            b["win"]=w
            g=b.iloc[::H]
            frames.append(g)
        G=pd.concat(frames)
        drift=G["fwd"].mean()
        G["um"]=-(G["fwd"]-drift)  # short-signed unusual
        G["coin"]=coin
        G["day"]=pd.to_datetime(G["timestamp"]).dt.floor("D")
        rows.append(G)
    A=pd.concat(rows)
    F=A[A["fc"]&A["fwd"].notna()].copy()
    out={}
    out["n_fc_cases"]=len(F)
    out["mean_um_all_fc"]=F["um"].mean()
    out["t_all_fc"]=stats.ttest_1samp(F["um"],0).statistic
    res=[]
    for f in ["s7","s3","s1","s20","dist50","rangepos","clv","vrel","volchg","sd","age"]:
        x=F[[f,"um"]].dropna()
        if len(x)<30: continue
        rho,p=stats.spearmanr(x[f],x["um"])
        q=pd.qcut(x[f],5,labels=False,duplicates="drop")
        m=x.groupby(q)["um"].mean()
        res.append(dict(f=f,n=len(x),rho=rho,p=p,q0=m.iloc[0],q1=m.iloc[1],q2=m.iloc[2],q3=m.iloc[3],q4=m.iloc[-1]))
    out["features"]=pd.DataFrame(res)
    out["weekday"]=F.groupby("wd")["um"].agg(["count","mean"])
    out["by_window"]=F.groupby("win")["um"].agg(["count","mean"])
    out["by_coin"]=F.groupby("coin")["um"].agg(["count","mean"])
    # book on regime days
    d=[]
    for coin,ws in data["days"].items():
        for w,dd in ws.items():
            x=dd.copy(); x["coin"]=coin; x["win"]=w; d.append(x)
    D=pd.concat(d)
    out["book_ret_desc"]=D["book_return"].describe()
    return out
