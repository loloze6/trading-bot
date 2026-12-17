def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    allret={}
    for coin,ws in data["bars"].items():
        rr=[]
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            r=b["close"].pct_change()
            rr.append(r.dropna())
        allret[coin]=pd.concat(rr).mean()
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"],utc=True)
            c=b["close"].values
            n=len(b)
            vol=pd.Series(c).pct_change().rolling(20).std().values
            for i in range(n-1):
                if ts.iloc[i].weekday()!=4: continue
                f=b["forecast"].iloc[i]
                if pd.isna(f) or f==0: continue
                d=dict(coin=coin,w=w,day=ts.iloc[i].normalize(),year=ts.iloc[i].year,f=f,
                       pos=b["postRebalance_current_allocation"].iloc[i],
                       sat=c[i+1]/c[i]-1,mu=allret[coin],vol=vol[i],
                       trend=b["regime_trend"].iloc[i],ag=b["regime_agitation"].iloc[i])
                d["wkend"]=c[i+2]/c[i]-1 if i+2<n else np.nan
                d["sun"]=c[i+2]/c[i+1]-1 if i+2<n else np.nan
                d["wk"]=c[i+7]/c[i]-1 if i+7<n else np.nan
                d["fri"]=c[i]/c[i-1]-1 if i>=1 else np.nan
                rows.append(d)
    df=pd.DataFrame(rows)
    df["s"]=np.sign(df.f)
    df["ex"]=df.sat-df.mu
    df["xs"]=df.sat-df.groupby("day").sat.transform("mean")
    df["ncoin"]=df.groupby("day").sat.transform("count")
    def tday(v,col):
        g=v.assign(z=v[col]).groupby("day").z.sum()
        m=v[col].mean()
        return pd.Series({"n":len(v),"days":len(g),"mean%":m*100,"t":g.mean()/g.std()*np.sqrt(len(g)) if len(g)>2 else np.nan})
    out={}
    for col in ["ex","xs"]:
        df["sx_"+col]=df.s*df[col]
    df["sx_wk"]=df.s*(df.wkend-2*df.mu); df["sx_sun"]=df.s*(df.sun-df.mu); df["sx_7"]=df.s*(df.wk-7*df.mu)
    df["sx_fri"]=df.s*(df.fri-df.mu)
    out["by_measure"]=pd.DataFrame({k:tday(df.dropna(subset=[k]),k) for k in ["sx_ex","sx_xs","sx_wk","sx_sun","sx_7","sx_fri"]}).T
    out["by_coin"]=df.groupby("coin").apply(lambda v:tday(v,"sx_ex"))
    out["by_year"]=df.groupby("year").apply(lambda v:tday(v,"sx_ex"))
    out["by_side"]=df.groupby("s").apply(lambda v:tday(v,"ex"))
    df["q"]=pd.qcut(df.f,5,labels=False)
    out["by_fq_raw_sat_ex"]=df.groupby("q").apply(lambda v:pd.concat([tday(v,"ex"),pd.Series({"fmean":v.f.mean(),"xs%":v.xs.mean()*100})]))
    out["by_trend"]=df.groupby("trend").apply(lambda v:tday(v,"sx_ex"))
    out["by_ag"]=df.groupby("ag").apply(lambda v:tday(v,"sx_ex"))
    out["by_regime"]=df.groupby(["trend","ag"]).apply(lambda v:tday(v,"sx_ex"))
    df["af"]=df.f.abs()
    df["aq"]=pd.qcut(df.af,4,labels=False)
    out["by_absf"]=df.groupby("aq").apply(lambda v:tday(v,"sx_ex"))
    out["sat_raw_mean_by_coin%"]=df.groupby("coin").ex.mean()*100
    out["corr_f_ex"]=float(df[["f","ex"]].corr().iloc[0,1]); out["corr_f_xs"]=float(df[["f","xs"]].corr().iloc[0,1])
    return out
