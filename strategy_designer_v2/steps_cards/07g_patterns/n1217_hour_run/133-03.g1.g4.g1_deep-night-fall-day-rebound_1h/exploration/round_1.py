def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        # drift over all windows: mean 24h return on grid
        g=[]
        for w,b in ws.items():
            c=b["close"].values
            idx=np.arange(0,len(c)-24,24)
            g.append(c[idx+24]/c[idx]-1)
        drift=np.concatenate(g).mean() if g else 0
        usual=np.concatenate(g).std() if g else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"])+pd.Timedelta(hours=1)
            c=b["close"]
            r4=c/c.shift(4)-1
            sc=r4/r4.abs().rolling(720,min_periods=240).mean()
            r1=c/c.shift(1)-1
            vol=b["volume"]
            fwd24=c.shift(-24)/c-1-drift
            fwd4=c.shift(-4)/c-1
            df=pd.DataFrame({"coin":coin,"w":w,"hour":ts.dt.hour,"day":ts.dt.floor("D"),
                "wd":ts.dt.weekday,"sc":sc,"r1":r1,"vol":vol,"f24":fwd24/usual,"f24raw":fwd24,"f4":fwd4,
                "trend":b["regime_trend"],"ag":b["regime_agitation"],"alloc":b["postRebalance_current_allocation"]})
            rows.append(df)
    D=pd.concat(rows,ignore_index=True)
    def clus(x,y,day):
        m=x.notna()&y.notna(); x=x[m];y=y[m];day=day[m]
        X=np.column_stack([np.ones(len(x)),x.values]); 
        beta=np.linalg.lstsq(X,y.values,rcond=None)[0]
        e=y.values-X@beta
        XtXi=np.linalg.inv(X.T@X)
        s=pd.DataFrame(X*e[:,None]).groupby(day.values).sum().values
        V=XtXi@(s.T@s)@XtXi
        return beta[1],beta[1]/np.sqrt(V[1,1]),len(x),day.nunique()
    out={}
    # slope of next-24h excess (in usual moves) on scaled 4h return, by close hour
    res=[]
    for h in range(24):
        d=D[D.hour==h]
        sl,t,n,nd=clus(d.sc,d.f24,d.day)
        res.append((h,sl,t,n,nd))
    out["slope_f24_on_sc4_by_hour"]=pd.DataFrame(res,columns=["hour","slope","t","n","days"])
    # mean hourly return by hour, t by day
    hh=D.groupby("hour")["r1"].agg(["mean","std","count"])
    hh["t"]=hh["mean"]/(hh["std"]/np.sqrt(hh["count"]))
    hh["volshare"]=D.groupby("hour")["vol"].mean()/D.groupby("hour")["vol"].mean().mean()
    out["hourly_ret_by_hour"]=hh
    # mean daily coin return by weekday
    dd=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            x=d.copy(); x["wd"]=pd.to_datetime(x["day"]).dt.weekday; dd.append(x)
    DD=pd.concat(dd)
    wk=DD.groupby("wd")[["coin_return","book_return"]].agg(["mean","count"])
    out["weekday"]=wk
    # by regime: slope at hour 1-2 and all-hours (hour 0 grid)
    res=[]
    d12=D[D.hour.isin([1,2])]
    for (tr,ag),d in D[D.hour==2].groupby(["trend","ag"]):
        if len(d)<200: continue
        sl,t,n,nd=clus(d.sc,d.f24,d.day); res.append((tr,ag,sl,t,n,d.f24raw.mean()))
    out["slope_h2_by_regime"]=pd.DataFrame(res,columns=["trend","ag","slope","t","n","meanexcess"])
    # large moves: deciles of sc at all hours, next 24 excess (hour 0 grid to be independent per day)
    d0=D[D.hour==0].dropna(subset=["sc","f24"])
    d0["q"]=pd.qcut(d0.sc,10,labels=False)
    out["h0_sc_decile_f24"]=d0.groupby("q").agg(sc=("sc","mean"),f24=("f24raw","mean"),n=("f24","count"))
    # same at all hours pooled by decile of sc, 4h fwd excess? use hour grid sum
    D["absr1"]=D.r1.abs()
    out["absret_by_hour"]=D.groupby("hour")["absr1"].mean()
    return out
