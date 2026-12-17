def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values
            low20=b["low"].rolling(20,min_periods=20).min().values
            n=len(b)
            for i in range(0,n-10,10):
                r=c[i+10]/c[i]-1
                rows.append(dict(coin=coin,win=w,i=i,ts=b["timestamp"].iloc[i],r=r,
                                 fc=b["forecast"].iloc[i],reg=b["regime"].iloc[i],
                                 tr=b["regime_trend"].iloc[i],ag=b["regime_agitation"].iloc[i],
                                 h=c[i]/low20[i]-1 if not np.isnan(low20[i]) else np.nan,
                                 mom=c[i]/c[i-10]-1 if i>=10 else np.nan))
    d=pd.DataFrame(rows)
    drift=d.groupby("coin")["r"].mean()
    d["ex"]=-(d["r"]-d["coin"].map(drift))
    d["tot"]=-d["r"]
    d["day"]=pd.to_datetime(d["ts"]).dt.floor("D")
    d["year"]=pd.to_datetime(d["ts"]).dt.year
    def tstat(g):
        s=g.groupby("day")["ex"].sum(); n=len(s)
        if n<3: return pd.Series(dict(n=len(g),days=n,mean=g["ex"].mean(),tot=g["tot"].mean(),t=np.nan))
        t=g["ex"].sum()/n/(s.std(ddof=1)/np.sqrt(n))
        return pd.Series(dict(n=len(g),days=n,mean=g["ex"].mean(),tot=g["tot"].mean(),t=t))
    cases=d[d.fc<0].copy()
    out={}
    out["all cases"]=tstat(cases)
    out["non-cases (flat grid bars)"]=tstat(d[d.fc>=0])
    cases["fq"]=pd.qcut(cases["fc"].abs(),4,labels=["q1 low","q2","q3","q4 high"])
    out["by |forecast| quartile"]=cases.groupby("fq").apply(tstat)
    cases["hq"]=pd.qcut(cases["h"],4,labels=["h1 at low","h2","h3","h4 high"])
    out["by raw height quartile"]=cases.groupby("hq").apply(tstat)
    out["by trend"]=cases.groupby("tr").apply(tstat)
    out["by agitation"]=cases.groupby("ag").apply(tstat)
    out["by trend+agit"]=cases.groupby(["tr","ag"]).apply(tstat)
    out["by coin"]=cases.groupby("coin").apply(tstat)
    out["by year"]=cases.groupby("year").apply(tstat)
    cases["mq"]=pd.qcut(cases["mom"],3,labels=["m fell","m mid","m rose"])
    out["by prior 10d return tercile"]=cases.groupby("mq").apply(tstat)
    d2=d[d.fc>=0].copy()
    out["non-cases by trend"]=d2.groupby("tr").apply(tstat)
    return out
