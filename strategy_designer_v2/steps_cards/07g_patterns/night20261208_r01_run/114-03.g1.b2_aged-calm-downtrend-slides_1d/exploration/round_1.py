def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            n=len(b)
            f10=c.shift(-10)/c-1
            p5=c/c.shift(5)-1
            p20=c/c.shift(20)-1
            r1=c.pct_change()
            vol20=r1.rolling(20).std()
            rng=(b["high"]-b["low"])/c
            # age of falling state within window
            fall=(b["regime_trend"]=="falling").astype(int)
            age=fall.groupby((fall!=fall.shift()).cumsum()).cumsum()
            # dist from 20d high/low
            hi20=c.rolling(20).max(); lo20=c.rolling(20).min()
            pos20=(c-lo20)/(hi20-lo20)
            wd=pd.to_datetime(b["timestamp"]).dt.weekday
            for i in range(0,n,10):
                if i+10<n:
                    rows.append(dict(coin=coin,w=w,reg=f"{b.regime_trend[i]} {b.regime_agitation[i]}",
                        f10=f10[i],p5=p5[i],p20=p20[i],vol=vol20[i],rng=rng[i],age=age[i],pos20=pos20[i],
                        fc=b["forecast"][i],alloc=b["postRebalance_current_allocation"][i],wd=wd[i]))
    d=pd.DataFrame(rows)
    d["ex"]=d.f10-d.groupby("coin").f10.transform("mean")
    def summ(g):
        x=g.ex.dropna()
        return pd.Series(dict(n=len(x),mean=x.mean(),t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan))
    out={}
    out["by regime"]=d.groupby("reg").apply(summ)
    fc=d[d.reg=="falling calm"].copy()
    out["fc by p5 quintile"]=fc.groupby(pd.qcut(fc.p5,5,labels=False)).apply(summ)
    out["fc by p20 quintile"]=fc.groupby(pd.qcut(fc.p20,5,labels=False)).apply(summ)
    out["fc by pos20 quintile"]=fc.groupby(pd.qcut(fc.pos20,5,labels=False,duplicates="drop")).apply(summ)
    out["fc by vol tercile"]=fc.groupby(pd.qcut(fc.vol,3,labels=False)).apply(summ)
    out["fc by age bins"]=fc.groupby(pd.cut(fc.age,[0,20,40,60,90,400])).apply(summ)
    out["fc by coin"]=fc.groupby("coin").apply(summ)
    out["fc by window"]=fc.groupby("w").apply(summ)
    allr=d.dropna(subset=["p5"])
    out["all by p5 quintile"]=allr.groupby(pd.qcut(allr.p5,5,labels=False)).apply(summ)
    out["all by p20 quintile x trend"]=allr.assign(tr=allr.reg.str.split().str[0]).groupby(["tr",pd.qcut(allr.p20,3,labels=False)]).apply(summ)
    # book daily by regime
    dd=[]
    for coin,ws in data["days"].items():
        for w,x in ws.items():
            dd.append(x.assign(coin=coin,w=w))
    dd=pd.concat(dd)
    out["book daily by window (mean bps, n)"]=dd.groupby("w").book_return.agg(lambda s:s.mean()*1e4).to_frame("bps").join(dd.groupby("w").book_return.count().rename("n"))
    return out
