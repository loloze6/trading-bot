def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin, ws in data["bars"].items():
        for w, df in ws.items():
            d=df.reset_index(drop=True).copy()
            c=d["close"].astype(float)
            r=c.pct_change()
            vol=r.rolling(30,min_periods=20).std()
            hi=c.rolling(90,min_periods=20).max()
            age=c.rolling(90,min_periods=20).apply(lambda x: len(x)-1-np.argmax(x),raw=True)
            depth=-(c/hi-1)/vol
            speed=depth/age.replace(0,np.nan)
            r3=-(c/c.shift(3)-1)/(vol*np.sqrt(3))
            r1=-r/vol
            fa=(d["regime_trend"]=="falling")&(d["regime_agitation"]=="agitated")
            for h in (1,3,5,10):
                fwd=c.shift(-h)/c-1
                idx=np.arange(0,len(d),h)
                for i in idx:
                    if np.isnan(fwd.iloc[i]): continue
                    rows.append(dict(coin=coin,w=w,h=h,year=pd.Timestamp(d["timestamp"].iloc[i]).year,
                        ts=d["timestamp"].iloc[i],fa=bool(fa.iloc[i]),fwd=fwd.iloc[i],
                        depth=depth.iloc[i],age=age.iloc[i],speed=speed.iloc[i],r3=r3.iloc[i],r1=r1.iloc[i],
                        fc=d["forecast"].iloc[i]))
    X=pd.DataFrame(rows)
    X["mu"]=X.groupby(["coin","h"])["fwd"].transform("mean")
    X["ex"]=X["fwd"]-X["mu"]
    F=X[X.fa].copy()
    out={}
    def summ(g):
        dd=g.groupby("ts")["ex"].sum()
        n=len(g); m=g["ex"].mean()
        t=dd.mean()/(dd.std(ddof=1)/np.sqrt(len(dd))) if len(dd)>2 else np.nan
        return pd.Series(dict(n=n,days=len(dd),mean_ex=m,t_day=t,mean_tot=g["fwd"].mean()))
    out["FA_all_by_h"]=F.groupby("h").apply(summ)
    out["all_bars_by_h"]=X.groupby("h").apply(summ)
    for v in ["speed","age","depth","r3","r1"]:
        G=F.dropna(subset=[v]).copy()
        G["q"]=G.groupby("h")[v].transform(lambda s: pd.qcut(s.rank(method="first"),3,labels=False))
        out["FA_"+v+"_terciles"]=G.groupby(["h","q"]).apply(summ)
    G=F.dropna(subset=["age","depth"]).copy()
    G["young"]=G["age"]<=G.groupby("h")["age"].transform("median")
    G["deep"]=G["depth"]>G.groupby("h")["depth"].transform("median")
    out["FA_young_x_deep"]=G.groupby(["h","young","deep"]).apply(summ)
    G5=F[F.h==5]
    out["FA_h5_by_coin"]=G5.groupby("coin").apply(summ)
    out["FA_h5_by_year"]=G5.groupby("year").apply(summ)
    return out
