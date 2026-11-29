def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True)
            if len(b)<120: continue
            rng=(b.high-b.low)
            wr=rng/rng.rolling(84,min_periods=42).mean()
            clv=(b.close-b.low)/rng.replace(0,np.nan)
            r6=b.close/b.close.shift(6)-1
            sd6=(np.log(b.close).diff().rolling(84,min_periods=42).std()*np.sqrt(6))
            tr=b.close/b.close.shift(360)-1
            f6=b.close.shift(-6)/b.close-1
            ts=pd.to_datetime(b.timestamp)
            df=pd.DataFrame(dict(coin=coin,win=w,wr=wr,clv=clv,r6=r6,r6z=np.log1p(r6)/sd6,tr=tr,f6=f6,
                                 rising=(b.regime=="unknown"),yr=ts.dt.year,day=ts.dt.floor("D"),
                                 alloc=b.postRebalance_current_allocation))
            rows.append(df.iloc[::6])
    G=pd.concat(rows).dropna(subset=["wr","f6","clv","r6z"])
    G["ex"]=G.f6-G.groupby("coin").f6.transform("mean")
    def ct(d,col="ex"):
        x=d[col]; n=len(x)
        if n<10: return pd.Series(dict(n=n,mean=np.nan,median=np.nan,t_day=np.nan,days=0))
        dev=x-x.mean(); S=dev.groupby(d.day).sum()
        se=np.sqrt((S**2).sum())/n
        return pd.Series(dict(n=n,mean=x.mean(),median=x.median(),t_day=x.mean()/se,days=S.size))
    def cslope(d,xcol):
        d=d.dropna(subset=[xcol]); x=d[xcol]-d[xcol].mean(); y=d.ex-d.ex.mean()
        b=(x*y).sum()/(x*x).sum(); e=y-b*x
        S=(x*e).groupby(d.day).sum(); se=np.sqrt((S**2).sum())/(x*x).sum()
        return pd.Series(dict(n=len(d),slope=b,t_day=b/se,days=S.size))
    out={}
    R=G[G.rising].copy(); N=G[~G.rising].copy()
    R["wq"]=pd.qcut(R.wr,5,labels=False)
    out["R_wq_clustered"]=R.groupby("wq").apply(ct)
    out["R_wq0_by_coin"]=R[R.wq==0].groupby("coin").apply(ct)
    out["R_wq0_by_year"]=R[R.wq==0].groupby("yr").apply(ct)
    R["logwr"]=np.log(R.wr); R["inv"]=-np.log(R.wr)
    R["sw"]=R.wr*(2*R.clv-1)
    out["R_slopes"]=pd.DataFrame({"logwr":cslope(R,"logwr"),"signed_width":cslope(R,"sw"),
                                  "clv":cslope(R,"clv"),"r6z":cslope(R,"r6z")}).T
    R["cq"]=pd.cut(R.clv,[-.01,1/3,2/3,1.01],labels=["low","mid","high"])
    out["R_top2wq_by_close"]=R[R.wq>=3].groupby("cq").apply(ct)
    out["R_sw_by_year"]=R.groupby("yr").apply(lambda d: cslope(d,"sw"))
    # non-rising: 1-day return reversal
    N["zq"]=pd.qcut(N.r6z,5,labels=False)
    out["N_r6z_q"]=N.groupby("zq").apply(ct)
    N["prof"]=np.where(N.tr.isna(),"unk",np.where(N.tr< -0.10,"falling","choppy"))
    out["N_r6z_slope_by_prof"]=N.groupby("prof").apply(lambda d: cslope(d,"r6z"))
    out["N_r6z_slope_by_year"]=N.groupby("yr").apply(lambda d: cslope(d,"r6z"))
    out["N_r6z_slope_by_coin"]=N.groupby("coin").apply(lambda d: cslope(d,"r6z"))
    Nc=N[N.prof=="choppy"].copy()
    if len(Nc)>100:
        Nc["zq"]=pd.qcut(Nc.r6z,5,labels=False)
        out["Nchoppy_r6z_q"]=Nc.groupby("zq").apply(ct)
    out["R_r6z_slope"]=cslope(R,"r6z")
    return out
