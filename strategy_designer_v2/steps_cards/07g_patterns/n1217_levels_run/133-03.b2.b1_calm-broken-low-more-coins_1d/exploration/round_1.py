def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=10
    rows=[];daily=[];book=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].values
            n=len(b)
            r1=pd.Series(c).pct_change()
            vol=r1.rolling(60,min_periods=30).std()
            z=r1/vol.shift(1)
            lo90=b["low"].rolling(90,min_periods=60).min().shift(1)
            hi90=b["high"].rolling(90,min_periods=60).max().shift(1)
            ret20=pd.Series(c).pct_change(20)
            for i in range(0,n-H,H):
                rows.append(dict(coin=coin,w=w,f=b["forecast"].iat[i],tr=b["regime_trend"].iat[i],ag=b["regime_agitation"].iat[i],
                    fwd=c[i+H]/c[i]-1,z=z.iat[i],dlo=c[i]/lo90.iat[i]-1 if pd.notna(lo90.iat[i]) else np.nan,
                    dhi=c[i]/hi90.iat[i]-1 if pd.notna(hi90.iat[i]) else np.nan,r20=ret20.iat[i],ts=b["timestamp"].iat[i],
                    pos=b["postRebalance_current_allocation"].iat[i]))
            for i in range(n-1):
                daily.append(dict(coin=coin,w=w,wd=pd.Timestamp(b["timestamp"].iat[i+1]).dayofweek,nxt=c[i+1]/c[i]-1,
                    tr=b["regime_trend"].iat[i],ag=b["regime_agitation"].iat[i],z=z.iat[i],
                    g=b["postRebalance_current_allocation"].iat[i]*(c[i+1]/c[i]-1)))
    d=pd.DataFrame(rows);D=pd.DataFrame(daily)
    drift=d.groupby("coin")["fwd"].mean()
    d["ex"]=d["fwd"]-d["coin"].map(drift)
    out={}
    def summ(g):
        return pd.Series(dict(n=len(g),mean_ex=g["ex"].mean(),t=stats.ttest_1samp(g["ex"],0).statistic if len(g)>2 else np.nan))
    out["fwd10 excess by trend x agitation"]=d.groupby(["tr","ag"]).apply(summ)
    s=d[d.f<0]
    out["short-forecast cases by trend"]=s.groupby("tr").apply(summ)
    s=s.copy();s["q"]=pd.qcut(-s["f"],3,labels=False,duplicates="drop")
    out["short cases by forecast tercile"]=s.groupby("q").apply(summ)
    dd=d.dropna(subset=["dlo"]).copy();dd["q"]=pd.qcut(dd["dlo"],5,labels=False)
    out["by distance above 90d low quintile x agitation"]=dd.groupby(["ag","q"]).apply(summ)
    dh=d.dropna(subset=["dhi"]).copy();dh["q"]=pd.qcut(dh["dhi"],5,labels=False)
    out["by distance below 90d high quintile x agitation"]=dh.groupby(["ag","q"]).apply(summ)
    dz=d.dropna(subset=["z"]).copy();dz["q"]=pd.cut(dz["z"],[-99,-2,-1,1,2,99])
    out["by last-day z x agitation"]=dz.groupby(["ag","q"]).apply(summ)
    D["ex1"]=D["nxt"]-D.groupby("coin")["nxt"].transform("mean")
    out["next-day excess by weekday"]=D.groupby("wd")["ex1"].agg(["count","mean",lambda x:stats.ttest_1samp(x,0).statistic])
    out["book bar gain by trend (calm)"]=D[D.ag=="calm"].groupby("tr")["g"].agg(["count","mean",lambda x:stats.ttest_1samp(x,0).statistic])
    dr=d.dropna(subset=["r20"]).copy();dr["q"]=pd.qcut(dr["r20"],5,labels=False)
    out["by 20d return quintile x agitation"]=dr.groupby(["ag","q"]).apply(summ)
    return out
