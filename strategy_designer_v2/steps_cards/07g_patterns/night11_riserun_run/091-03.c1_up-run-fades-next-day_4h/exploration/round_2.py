def explore(data):
    import numpy as np, pandas as pd
    H=6
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].values.astype(float); n=len(c)
            s=pd.Series(c)
            r=s.pct_change().values
            nu=np.zeros(n,int)
            for i in range(1,n):
                nu[i]=nu[i-1]+1 if r[i]>0 else 0
            tr=(s/s.shift(360)-1).values*100
            # agitation: 30d std of daily returns (6-bar) vs past year median -> approximated with 4h returns
            sd=s.pct_change().rolling(180).std()
            ag=(sd>sd.rolling(2190,min_periods=360).median()).astype(float).where(sd.rolling(2190,min_periods=360).median().notna()).values
            r6=(s/s.shift(6)-1).values
            usual=sd.values*np.sqrt(6)
            fwd=(s.shift(-H)/s-1).values
            hi=b["high"].values; lo=b["low"].values
            rng=(pd.Series(hi).rolling(6).max()-pd.Series(lo).rolling(6).min()).values
            clpos=((s-pd.Series(lo).rolling(6).min())/rng).values
            ts=pd.to_datetime(b["timestamp"])
            pos=b["postRebalance_current_allocation"].values
            for i in range(0,n,H):
                if np.isnan(fwd[i]) or np.isnan(r6[i]): continue
                rows.append(dict(coin=coin,w=w,nu=nu[i],tr=tr[i],ag=ag[i],r6=r6[i],z6=r6[i]/usual[i] if usual[i]>0 else np.nan,
                                 cp=clpos[i],fwd=fwd[i],day=ts[i].floor("D"),yr=ts[i].year,pos=pos[i]))
    d=pd.DataFrame(rows)
    d["drift"]=d.groupby("coin")["fwd"].transform("mean")
    d["u"]=d["fwd"]-d["drift"]
    def summ(x):
        dd=x.groupby("day")["u"].sum(); k=len(dd)
        t=dd.mean()/(dd.std(ddof=1)/np.sqrt(k)) if k>2 else np.nan
        return pd.Series(dict(n=len(x),days=k,mean_u=x["u"].mean(),t=t))
    d["trend"]=np.where(d.tr.isna(),np.nan,np.where(d.tr<-10,0,np.where(d.tr>10,2,1)))
    p=d.dropna(subset=["trend","ag","z6"]).copy()
    p["prof"]=p.trend.map({0:"fall",1:"chop",2:"rise"})+np.where(p.ag==1,"_ag","_calm")
    p["zq"]=p.groupby("prof")["z6"].transform(lambda x: pd.qcut(x,4,labels=False))
    out={}
    out["profile_by_z6_quart"]=p.groupby(["prof","zq"]).apply(summ)
    p["cq"]=p.groupby("prof")["cp"].transform(lambda x: pd.qcut(x,3,labels=False,duplicates="drop"))
    out["profile_by_closepos"]=p.groupby(["prof","cq"]).apply(summ)
    # slopes: u on z6 per profile, day-clustered approx via OLS t
    sl=[]
    for k,x in p.groupby("prof"):
        x=x.dropna(subset=["z6"]); X=x.z6.values; Y=x.u.values
        bta=np.cov(X,Y)[0,1]/np.var(X,ddof=1)
        res=Y-Y.mean()-bta*(X-X.mean())
        se=np.sqrt((res**2).sum()/(len(X)-2)/((X-X.mean())**2).sum())
        sl.append(dict(prof=k,n=len(x),slope=bta,t=bta/se))
    out["slope_u_on_z6"]=pd.DataFrame(sl).set_index("prof")
    f=p[p.prof.str.startswith("fall")]
    out["fall_nu2_by_year"]=f[f.nu==2].groupby("yr").apply(summ)
    # book trades
    tl=[]
    for coin,ws in data["trades"].items():
        for w,t in ws.items():
            if len(t): tl.append(t.assign(coin=coin))
    T=pd.concat(tl)
    T["dur_h"]=T.duration_minutes/60
    T["dq"]=pd.qcut(T.dur_h,4,labels=False,duplicates="drop")
    out["trades_by_duration"]=T.groupby("dq").agg(n=("dur_h","size"),dur=("dur_h","mean"),gross=("profit_loss_percent","mean"),net=("net_profit_loss_percent","mean"))
    out["trades_by_coin"]=T.groupby("coin").agg(n=("dur_h","size"),gross=("profit_loss_percent","mean"),net=("net_profit_loss_percent","mean"))
    return out
