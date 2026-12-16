def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=10
    rows=[]; drift={}
    for coin,ws in data["bars"].items():
        allg=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            g=b.index[::H]
            fwd=c.shift(-H)/c-1
            allg+=list(fwd.iloc[g].dropna())
        drift[coin]=np.mean(allg) if allg else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float); o=b["open"].astype(float); v=b["volume"].astype(float)
            r=c.pct_change()
            sd30=r.rolling(30,min_periods=20).std()
            d=pd.DataFrame({
                "fwd":c.shift(-H)/c-1,
                "fwd3":c.shift(-3)/c-1,
                "slip":(c/c.rolling(20).max()-1)/sd30,
                "ret5":(c/c.shift(5)-1)/(sd30*np.sqrt(5)),
                "ret20":(c/c.shift(20)-1)/(sd30*np.sqrt(20)),
                "ret1":r/sd30,
                "clv":(c-l)/(h-l).replace(0,np.nan),
                "width":((h-l)/c)/sd30,
                "volz":np.log(v/v.rolling(30,min_periods=20).mean()),
                "vol_ratio":r.rolling(10).std()/sd30,
                "upday_share10":(r>0).rolling(10).mean(),
                "dist_hi60":(c/c.rolling(60,min_periods=40).max()-1)/sd30,
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "rc":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                "pos":b["postRebalance_current_allocation"].astype(float),
                "usual":sd30,
            })
            # age in rising calm
            rc=d["rc"].values; age=np.zeros(len(d)); a=0
            for i in range(len(d)):
                a=a+1 if rc[i] else 0; age[i]=a
            d["age"]=age
            d=d.iloc[::H].copy()
            d["coin"]=coin; d["win"]=w; d["year"]=pd.to_datetime(b["timestamp"]).iloc[::H].dt.year.values
            d["ex"]=d["fwd"]-drift[coin]
            rows.append(d)
    D=pd.concat(rows); R=D[D.rc].dropna(subset=["ex"])
    out={}
    out["n_rc_cases"]=len(R); out["mean_ex_rc"]=R.ex.mean(); out["t_ex_rc"]=stats.ttest_1samp(R.ex,0).statistic
    res=[]
    for f in ["slip","ret5","ret20","ret1","clv","width","volz","vol_ratio","upday_share10","dist_hi60","age","usual"]:
        x=R[[f,"ex"]].dropna()
        if len(x)<30: continue
        rho,p=stats.spearmanr(x[f],x.ex)
        q=pd.qcut(x[f].rank(method="first"),3,labels=False)
        lo=x.ex[q==0]; hi=x.ex[q==2]
        res.append({"f":f,"n":len(x),"rho":rho,"p":p,"low3_ex":lo.mean(),"high3_ex":hi.mean(),"t_hi_minus_lo":stats.ttest_ind(hi,lo,equal_var=False).statistic})
    out["features"]=pd.DataFrame(res).set_index("f")
    out["by_weekday"]=R.groupby("wd").ex.agg(["count","mean"])
    out["by_year"]=R.groupby("year").ex.agg(["count","mean"])
    out["by_coin"]=R.groupby("coin").ex.agg(["count","mean"])
    return out
