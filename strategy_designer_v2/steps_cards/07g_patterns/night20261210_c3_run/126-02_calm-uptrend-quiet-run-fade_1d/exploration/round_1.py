def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    coinmean={}
    for coin,ws in data["bars"].items():
        r2=[]
        for w,b in ws.items():
            c=b["close"].values
            for i in range(0,len(c)-2,2):
                r2.append(c[i+2]/c[i]-1)
        coinmean[coin]=np.mean(r2) if r2 else 0
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            v=b["volume"].astype(float); c=b["close"].astype(float)
            m20=v.rolling(20).mean()
            ratio=v/m20
            below=(v<m20).astype(int)
            run=below.groupby((below==0).cumsum()).cumsum()
            r5v=v.rolling(5).mean()/m20
            ret5=c/c.shift(5)-1
            ret1=c/c.shift(1)-1
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            cl=(c-b["low"])/rng
            f1=c.shift(-1)/c-1; f2=c.shift(-2)/c-1; f5=c.shift(-5)/c-1
            vol20=ret1.rolling(20).std()
            ts=pd.to_datetime(b["timestamp"])
            rc=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            pos=b["postRebalance_current_allocation"]
            df=pd.DataFrame(dict(coin=coin,w=w,i=np.arange(len(b)),grid=(np.arange(len(b))%2==0),rc=rc,run=run,ratio=ratio,r5v=r5v,ret5=ret5,ret1=ret1,cl=cl,
              f1=f1,f2=f2,f5=f5,vol20=vol20,wd=ts.dt.weekday,yr=ts.dt.year,pos=pos,day=ts.dt.floor("D")))
            df["x2"]=-(df.f2-coinmean[coin])
            df["g1"]=pos*f1
            rows.append(df)
    d=pd.concat(rows)
    rcd=d[d.rc&d.grid].dropna(subset=["x2","ratio"])
    def summ(g):
        x=g["x2"]
        return pd.Series(dict(n=len(x),mean=x.mean(),t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan))
    out={}
    out["n_rc_grid"]=len(rcd)
    rcd["runb"]=pd.cut(rcd.run,[-1,0,1,2,4,7,100])
    out["by_run"]=rcd.groupby("runb").apply(summ)
    for col in ["ratio","r5v","ret5","ret1","cl","vol20"]:
        rcd[col+"_q"]=pd.qcut(rcd[col],5,labels=False,duplicates="drop")
        out["by_"+col]=rcd.groupby(col+"_q").apply(summ)
    out["by_wd"]=rcd.groupby("wd").apply(summ)
    out["by_yr"]=rcd.groupby("yr").apply(summ)
    out["by_coin"]=rcd.groupby("coin").apply(summ)
    # book: day-held gain by run length
    rcall=d[d.rc].dropna(subset=["g1"])
    held=rcall[rcall.pos<0]
    held["runb"]=pd.cut(held.run,[-1,0,1,2,4,7,100])
    out["book_gain_by_run_on_held"]=held.groupby("runb")["g1"].agg(["count","mean"])
    out["held_coin_f1_mean_short_dir"]=-(held.f1).mean()
    out["held_share_run0"]=(held.run==0).mean()
    return out
