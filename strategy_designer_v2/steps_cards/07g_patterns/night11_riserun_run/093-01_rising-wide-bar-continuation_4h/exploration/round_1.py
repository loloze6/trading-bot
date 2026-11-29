def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]; hr=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True)
            if len(b)<120: continue
            rng=(b.high-b.low)
            wr=rng/rng.rolling(84,min_periods=42).mean()
            clv=(b.close-b.low)/rng.replace(0,np.nan)
            r1=b.close/b.open-1
            sd=np.log(b.close).diff().rolling(84,min_periods=42).std()
            z=np.log(b.close/b.open)/sd
            ret12=b.close/b.close.shift(6)-1
            f6=b.close.shift(-6)/b.close-1
            f1=b.close.shift(-1)/b.close-1
            ts=pd.to_datetime(b.timestamp)
            rising=(b.regime=="unknown")
            df=pd.DataFrame(dict(coin=coin,win=w,wr=wr,clv=clv,z=z,r6=ret12,f6=f6,rising=rising,
                                 wd=ts.dt.weekday,hour=ts.dt.hour,yr=ts.dt.year,day=ts.dt.floor("D")))
            g=df.iloc[::6]
            rows.append(g)
            hr.append(pd.DataFrame(dict(coin=coin,hour=ts.dt.hour,f1=f1,rising=rising,wr=wr)))
    G=pd.concat(rows).dropna(subset=["wr","f6","clv","z"])
    G["ex"]=G.f6-G.groupby("coin").f6.transform("mean")
    def summ(s):
        return pd.Series(dict(n=len(s),mean_ex=s.mean(),t=s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan))
    out={}
    G["wq"]=G.groupby("rising").wr.transform(lambda x: pd.qcut(x,5,labels=False))
    out["wq_by_rising"]=G.groupby(["rising","wq"]).ex.apply(summ).unstack()
    def slope(d,x):
        s=stats.linregress(d[x],d.ex); return pd.Series(dict(n=len(d),slope=s.slope,t=s.slope/s.stderr))
    out["slope_wr_by_rising"]=G.groupby("rising").apply(lambda d: slope(d,"wr"))
    R=G[G.rising].copy()
    R["ct"]=pd.cut(R.clv,[-.01,1/3,2/3,1.01],labels=["low","mid","high"])
    out["rising_wq_x_close"]=R.groupby(["wq","ct"]).ex.mean().unstack()
    out["rising_wq_x_close_n"]=R.groupby(["wq","ct"]).ex.size().unstack()
    G["zq"]=G.groupby("rising").z.transform(lambda x: pd.qcut(x,5,labels=False))
    out["barz_q_by_rising"]=G.groupby(["rising","zq"]).ex.apply(summ).unstack()
    G["r6q"]=G.groupby("rising").r6.transform(lambda x: pd.qcut(x,5,labels=False))
    out["ret1d_q_by_rising"]=G.groupby(["rising","r6q"]).ex.apply(summ).unstack()
    out["rising_wd"]=R.groupby("wd").ex.apply(summ).unstack()
    out["rising_year_slope"]=R.groupby("yr").apply(lambda d: slope(d,"wr") if len(d)>30 else pd.Series(dtype=float))
    out["coin_slope_rising"]=R.groupby("coin").apply(lambda d: slope(d,"wr"))
    H=pd.concat(hr).dropna()
    H["ex"]=H.f1-H.groupby("coin").f1.transform("mean")
    out["hour_next_bar"]=H.groupby(["rising","hour"]).ex.apply(summ).unstack()
    # book
    D=[]
    for coin,wins in data["days"].items():
        for w,d in wins.items():
            D.append(d.assign(coin=coin,win=w))
    D=pd.concat(D).dropna(subset=["book_return"])
    D["yr"]=pd.to_datetime(D.day).dt.year
    out["book_by_year"]=D.groupby("yr")[["book_return","coin_return"]].mean()
    return out
