def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    allret={}
    for coin,ws in data["bars"].items():
        rr=[]
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            rr.append(b["close"].pct_change().dropna())
        allret[coin]=pd.concat(rr).mean()
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"],utc=True)
            wd=ts.dt.weekday.values
            c=b["close"].values
            n=len(b)
            fc=b["forecast"].values
            pos=b["postRebalance_current_allocation"].values
            tr=b["regime_trend"].values; ag=b["regime_agitation"].values
            for i in range(n-1):
                if wd[i]!=4: continue
                f=fc[i]
                if pd.isna(f) or f==0: continue
                d=dict(coin=coin,w=w,day=ts.iloc[i].normalize(),year=ts.iloc[i].year,f=f,pos=pos[i],
                       sat=c[i+1]/c[i]-1,mu=allret[coin],trend=tr[i],agit=ag[i])
                d["wkend"]=c[i+2]/c[i]-1 if i+2<n else np.nan
                d["sun"]=c[i+2]/c[i+1]-1 if i+2<n else np.nan
                d["wk7"]=c[i+7]/c[i]-1 if i+7<n else np.nan
                d["fri"]=c[i]/c[i-1]-1 if i>=1 else np.nan
                rows.append(d)
    df=pd.DataFrame(rows)
    df["s"]=np.sign(df["f"])
    df["ex"]=df["sat"]-df["mu"]
    df["xsx"]=df["sat"]-df.groupby("day")["sat"].transform("mean")
    def tday(v,col):
        v=v.dropna(subset=[col])
        g=v.groupby("day")[col].sum()
        return pd.Series({"n":len(v),"days":len(g),"mean%":v[col].mean()*100,
                          "t":g.mean()/g.std()*np.sqrt(len(g)) if len(g)>2 else np.nan})
    df["sx_ex"]=df["s"]*df["ex"]
    df["sx_xs"]=df["s"]*df["xsx"]
    df["sx_wkend"]=df["s"]*(df["wkend"]-2*df["mu"])
    df["sx_sun"]=df["s"]*(df["sun"]-df["mu"])
    df["sx_7d"]=df["s"]*(df["wk7"]-7*df["mu"])
    df["sx_fri"]=df["s"]*(df["fri"]-df["mu"])
    df["px_ex"]=df["pos"]*df["ex"]
    out={}
    out["by_measure"]=pd.DataFrame({k:tday(df,k) for k in ["px_ex","sx_ex","sx_xs","sx_wkend","sx_sun","sx_7d","sx_fri"]}).T
    out["by_coin"]=df.groupby("coin").apply(lambda v:tday(v,"sx_ex"))
    out["by_window"]=df.groupby("w").apply(lambda v:tday(v,"sx_ex"))
    out["by_side_raw_ex"]=df.groupby("s").apply(lambda v:tday(v,"ex"))
    df["q"]=pd.qcut(df["f"],5,labels=False)
    out["by_f_quintile_raw_ex"]=df.groupby("q").apply(lambda v:pd.concat([tday(v,"ex"),pd.Series({"fmean":v["f"].mean(),"xs%":v["xsx"].mean()*100})]))
    out["by_trend"]=df.groupby("trend").apply(lambda v:tday(v,"sx_ex"))
    out["by_agit"]=df.groupby("agit").apply(lambda v:tday(v,"sx_ex"))
    out["by_regime"]=df.groupby(["trend","agit"]).apply(lambda v:tday(v,"sx_ex"))
    df["aq"]=pd.qcut(df["f"].abs(),4,labels=False)
    out["by_absf_quartile"]=df.groupby("aq").apply(lambda v:tday(v,"sx_ex"))
    out["sat_ex_by_coin%"]=df.groupby("coin")["ex"].mean()*100
    out["sat_ex_all"]=tday(df,"ex")
    out["corr_f_ex"]=float(df[["f","ex"]].corr().iloc[0,1])
    out["corr_f_xs"]=float(df[["f","xsx"]].corr().iloc[0,1])
    return out
