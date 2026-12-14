def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].astype(float).values
            allr.append(pd.Series(c).pct_change().dropna())
        drift=pd.concat(allr).mean()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float); o=b["open"].astype(float); v=b["volume"].astype(float)
            r=c.pct_change()
            sd=r.rolling(20).std()
            df=pd.DataFrame({
              "coin":coin,"w":w,"pos":np.arange(len(b)),
              "z":r/sd,
              "vr":v/v.rolling(20).mean(),
              "clv":(c-l)/(h-l).replace(0,np.nan),
              "rng":(h-l)/c/sd,
              "r5":c/c.shift(5)-1,
              "rp20":(c-l.rolling(20).min())/(h.rolling(20).max()-l.rolling(20).min()),
              "n1":c.shift(-1)/c-1,
              "n3":c.shift(-3)/c-1,
              "drift":drift,
              "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
              "ca":(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated"),
              "sd":sd,
            })
            df["r5z"]=df["r5"]/(sd*np.sqrt(5))
            df["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(df)
    d=pd.concat(rows,ignore_index=True)
    ca=d[d.ca].copy()
    ca["s1"]=-(ca.n1-ca.drift)   # short excess 1d
    ca["s3"]=-(ca.n3-3*ca.drift)
    def summ(g,col="s1",grid=1):
        x=g if grid==1 else g[g.pos%grid==0]
        x=x.dropna(subset=[col])
        if len(x)<3: return pd.Series({"n":len(x),"mean":np.nan,"t":np.nan})
        pd_=x.groupby("day")[col].apply(lambda s:(s-x[col].mean()).sum())
        se=np.sqrt((pd_**2).sum())/len(x)
        return pd.Series({"n":len(x),"days":x.day.nunique(),"mean":x[col].mean(),"t":x[col].mean()/se if se>0 else np.nan})
    out={}
    out["ca_share_coin_days"]=len(ca)/len(d)
    out["ca_all_s1"]=summ(ca)
    zb=pd.cut(ca.z,[-99,-2,-1,0,1,2,99])
    out["by_z_s1"]=ca.groupby(zb).apply(summ)
    out["by_z_s3"]=ca.groupby(zb).apply(lambda g:summ(g,"s3",3))
    up=ca[ca.z>=1]
    out["up_z1_by_clv_s1"]=up.groupby(pd.qcut(up.clv,3,duplicates="drop")).apply(summ)
    out["up_z1_by_vr_s1"]=up.groupby(pd.qcut(up.vr,3,duplicates="drop")).apply(summ)
    out["all_by_clv_s1"]=ca.groupby(pd.qcut(ca.clv,5,duplicates="drop")).apply(summ)
    out["all_by_rp20_s1"]=ca.groupby(pd.qcut(ca.rp20,5,duplicates="drop")).apply(summ)
    out["all_by_r5z_s1"]=ca.groupby(pd.qcut(ca.r5z,5,duplicates="drop")).apply(summ)
    out["all_by_r5z_s3"]=ca.groupby(pd.qcut(ca.r5z,5,duplicates="drop")).apply(lambda g:summ(g,"s3",3))
    out["all_by_rng_s1"]=ca.groupby(pd.qcut(ca.rng,5,duplicates="drop")).apply(summ)
    out["all_by_vr_s1"]=ca.groupby(pd.qcut(ca.vr,5,duplicates="drop")).apply(summ)
    out["by_weekday_s1"]=ca.groupby("wd").apply(summ)
    out["by_coin_s1"]=ca.groupby("coin").apply(summ)
    out["corr_s1"]=ca[["s1","z","vr","clv","rng","r5z","rp20"]].corr()["s1"]
    return out
