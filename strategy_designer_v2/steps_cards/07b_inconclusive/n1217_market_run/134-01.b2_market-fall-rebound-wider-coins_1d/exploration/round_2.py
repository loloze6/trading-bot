def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]
            d=pd.DataFrame({"coin":coin,"w":w,"f":b["forecast"].astype(float),
                "r1":c.shift(-1)/c-1,"ag":b["regime_agitation"],"tr":b["regime_trend"],
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year":pd.to_datetime(b["timestamp"]).dt.year})
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    D["mu"]=D.groupby("coin")["r1"].transform("mean")
    D["x1"]=D["r1"]-D["mu"]
    def tday(df,col="x1",wcol=None):
        df=df.dropna(subset=[col])
        if len(df)<3: return pd.Series({"mean%":np.nan,"t":np.nan,"days":0,"n":len(df)})
        w=df[wcol] if wcol else pd.Series(1.0,index=df.index)
        W=w.sum(); mean=(df[col]*w).sum()/W
        g=((df[col]-mean)*w).groupby(df["day"]).sum()
        se=np.sqrt((g**2).sum())/W
        return pd.Series({"mean%":100*mean,"t":mean/se if se>0 else np.nan,"days":g.size,"n":len(df)})
    out={}
    S=D[D["f"]>0].copy()
    A=S[S["ag"]=="agitated"].copy(); C=S[S["ag"]=="calm"].copy()
    A["ft"]=pd.qcut(A["f"],3,labels=["low","mid","high"])
    C["ft"]=pd.qcut(C["f"],3,labels=["low","mid","high"])
    out["agitated_by_forecast_third"]=A.groupby("ft").apply(lambda g: pd.concat([tday(g),pd.Series({"fmean":g["f"].mean()})]))
    out["calm_by_forecast_third"]=C.groupby("ft").apply(lambda g: pd.concat([tday(g),pd.Series({"fmean":g["f"].mean()})]))
    out["agitated_by_window"]=A.groupby("w").apply(lambda g: tday(g,wcol="f"))
    out["agitated_by_year"]=A.groupby("year").apply(lambda g: tday(g,wcol="f"))
    out["agitated_by_coin"]=A.groupby("coin").apply(lambda g: tday(g,wcol="f"))
    # agitated: market up days for comparison
    out["agitated_up_days"]=tday(D[(D["ag"]=="agitated")&(D["f"]<=0)])
    out["calm_up_days"]=tday(D[(D["ag"]=="calm")&(D["f"]<=0)])
    a=A.groupby("day")["x1"].mean(); c=C.groupby("day")["x1"].mean()
    tt=stats.ttest_ind(a,c,equal_var=False)
    out["agit_minus_calm_daymeans"]=pd.Series({"diff%":100*(a.mean()-c.mean()),"t":tt.statistic,"na":len(a),"nc":len(c)})
    # graded slope within agitated, day-clustered
    sl=stats.linregress(A["f"],A["x1"].fillna(0))
    out["agitated_slope_per_10_forecast%"]=1000*sl.slope
    out["agitated_corr_f_x1"]=A[["f","x1"]].corr().iloc[0,1]
    return out
