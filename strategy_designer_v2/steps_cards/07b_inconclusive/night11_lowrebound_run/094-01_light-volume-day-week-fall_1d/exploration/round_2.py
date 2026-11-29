def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; v=b["volume"].astype(float)
            prior=v.shift(1).rolling(30,min_periods=30).mean()
            lr=np.log(v/prior)
            r1=b["close"].pct_change().values
            r60=b["close"]/b["close"].shift(60)-1
            dr=b["close"].pct_change()
            sd30=dr.rolling(30).std()
            agit=sd30.rolling(365,min_periods=120).apply(lambda x:(x<=x[-1]).mean(),raw=True)
            n=len(b)
            for i in range(0,n-7,7):
                rows.append(dict(coin=coin,w=w,year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                    day=pd.Timestamp(b["timestamp"].iloc[i]).normalize(),
                    lr=lr.iloc[i],r1=r1[i],r60=r60.iloc[i],ag=agit.iloc[i],
                    f3=c[i+3]/c[i]-1 if i+3<n else np.nan,
                    f7=c[i+7]/c[i]-1,
                    f14=c[i+14]/c[i]-1 if i+14<n else np.nan))
    d=pd.DataFrame(rows)
    for h in ["f3","f7","f14"]:
        d["ex"+h]=d[h]-d.groupby("coin")[h].transform("mean")
    def tday(s,days):
        ok=s.notna(); s=s[ok]; days=days[ok]
        m=s.mean(); g=s.groupby(days).sum(); k=s.groupby(days).count()
        se=np.sqrt(((g-k*m)**2).sum())/len(s)
        return m,(m/se if se>0 else np.nan),len(g)
    def summ(df,col="exf7"):
        m,t,n=tday(df[col],df["day"]); return pd.Series(dict(n=df[col].notna().sum(),days=n,mean_ex=m,t=t))
    dd=d.dropna(subset=["lr"]).copy()
    dd["dec"]=pd.qcut(dd["lr"],10,labels=False)
    out={}
    out["by_lr_decile_7d"]=dd.groupby("dec").apply(summ)
    q1=dd[dd["lr"]<=dd["lr"].quantile(0.2)].copy()
    out["q1_lr_range"]=pd.Series(dict(lo=q1["lr"].min(),hi=q1["lr"].max(),med=q1["lr"].median()))
    out["q1_horizons"]=pd.DataFrame({h:summ(q1,"ex"+h) for h in ["f3","f7","f14"]}).T
    q1["dir"]=np.where(q1["r1"]>0,"up","down")
    out["q1_by_daydir"]=q1.groupby("dir").apply(summ)
    q1["trend"]=pd.cut(q1["r60"],[-9,-0.1,0.1,99],labels=["falling","choppy","rising"])
    out["q1_by_trend"]=q1.groupby("trend").apply(summ)
    q1["agit"]=np.where(q1["ag"]>0.5,"agitated",np.where(q1["ag"].notna(),"calm","na"))
    out["q1_by_agit"]=q1.groupby("agit").apply(summ)
    out["q1_by_year"]=q1.groupby("year").apply(summ)
    out["q1_by_coin"]=q1.groupby("coin").apply(summ)
    # slope within light half
    lt=dd[dd["lr"]<0]
    out["corr_lr_ex7_light"]=float(np.corrcoef(lt["lr"],lt["exf7"])[0,1])
    out["n_windows"]=dd["w"].nunique()
    return out
