def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    days=[]
    for coin,wins in data["bars"].items():
        # coin drift of 8-bar returns on non-overlapping grid
        d8=[]
        for w,b in wins.items():
            c=b["close"].values
            idx=np.arange(0,len(c)-8,8)
            d8+=list(c[idx+8]/c[idx]-1)
        drift=np.nanmean(d8) if d8 else 0
        for w,b in wins.items():
            b=b.copy()
            ts=pd.to_datetime(b["timestamp"],utc=True)
            c=b["close"]
            r4=c/c.shift(4)-1
            sc=r4.abs().rolling(720,min_periods=360).mean()
            z=(r4/sc).clip(-20,20)
            f8=c.shift(-8)/c-1
            f24=c.shift(-24)/c-1
            r24=c/c.shift(24)-1
            sc24=r24.abs().rolling(720,min_periods=360).mean()
            vol=b["volume"]
            df=pd.DataFrame({"coin":coin,"win":w,"hc":(ts.dt.hour+1)%24,"wd":ts.dt.weekday,
                "day":(ts+pd.Timedelta(hours=1)).dt.floor("D").astype("int64")//86400000000000,
                "z":z,"ex8":f8-drift,"f24":f24,"z24":r24/sc24,
                "tr":b["regime_trend"],"ag":b["regime_agitation"],"yr":ts.dt.year,
                "alloc":b["postRebalance_current_allocation"]})
            rows.append(df)
    A=pd.concat(rows).dropna(subset=["z","ex8"])
    def stat(g):
        x=-g["z"];y=g["ex8"]
        xm=x-x.mean()
        b=(xm*y).sum()/(xm**2).sum()
        e=y-y.mean()-b*xm
        s=(xm*e).groupby(g["day"]).sum()
        se=np.sqrt((s**2).sum())/(xm**2).sum()
        dirx=(np.sign(x)*y)
        big=g["z"].abs()>g["z"].abs().quantile(0.8)
        return pd.Series({"n":len(g),"slope_bps":b*1e4,"t":b/se,"dir_bps":dirx.mean()*1e4,
                          "dir_big_bps":dirx[big].mean()*1e4})
    out={}
    out["by close hour (fade 4h move, next 8h)"]=A.groupby("hc").apply(stat)
    T=A[A.hc==0]
    out["dayturn by trend"]=T.groupby("tr").apply(stat)
    out["dayturn by agitation"]=T.groupby("ag").apply(stat)
    out["dayturn by weekday"]=T.groupby("wd").apply(stat)
    out["dayturn by year"]=T.groupby("yr").apply(stat)
    T2=T.copy(); T2["zq"]=pd.qcut(T2["z"],10,labels=False,duplicates="drop")
    out["dayturn by z decile"]=T2.groupby("zq").agg(n=("z","size"),z=("z","mean"),ex8_bps=("ex8",lambda v:v.mean()*1e4))
    # 24h momentum/reversal at day turn, 24h fwd
    T3=T.dropna(subset=["z24","f24"]).copy(); T3["q"]=pd.qcut(T3["z24"],5,labels=False)
    out["dayturn z24 quintile -> next 24h"]=T3.groupby("q").agg(n=("z24","size"),z24=("z24","mean"),f24_bps=("f24",lambda v:v.mean()*1e4),t=("f24",lambda v:v.mean()/v.std()*np.sqrt(len(v))))
    # book daily by weekday and regime
    D=[]
    for coin,wins in data["days"].items():
        for w,d in wins.items():
            dd=d.copy(); dd["coin"]=coin; D.append(dd)
    D=pd.concat(D).dropna(subset=["book_return"])
    D["wd"]=pd.to_datetime(D["day"]).dt.weekday
    out["book daily by weekday"]=D.groupby("wd")["book_return"].agg(["count","mean","std"]).assign(t=lambda s:s["mean"]/s["std"]*np.sqrt(s["count"]))
    return out
