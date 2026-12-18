def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            sd=r1.rolling(20).std()
            z=r1/sd
            fwd5=c.shift(-5)/c-1
            fwd1=c.shift(-1)/c-1
            r5p=c/c.shift(5)-1
            r20p=c/c.shift(20)-1
            for i in range(0,len(b),5):
                if i+5>=len(b): break
                rows.append(dict(coin=coin,w=w,z=z.iloc[i],sd=sd.iloc[i],fwd5=fwd5.iloc[i],
                    r5p=r5p.iloc[i],r20p=r20p.iloc[i],
                    trend=b["regime_trend"].iloc[i],agit=b["regime_agitation"].iloc[i],
                    wd=pd.Timestamp(b["timestamp"].iloc[i]).weekday(),
                    fc=b["forecast"].iloc[i]))
    d=pd.DataFrame(rows).dropna(subset=["z","fwd5"])
    d["ex"]=d["fwd5"]-d.groupby("coin")["fwd5"].transform("mean")
    def summ(g):
        return pd.Series(dict(n=len(g),mean_ex=g["ex"].mean(),t=g["ex"].mean()/(g["ex"].std()/np.sqrt(len(g))) if len(g)>2 else np.nan))
    out={}
    d["zb"]=pd.cut(d["z"],[-99,-2,-1,-0.3,0.3,1,2,99])
    out["by signed z"]=d.groupby("zb").apply(summ)
    d["trreg"]=d["trend"]+"_"+d["agit"]
    big=d[d["z"].abs()>1.5]
    out["big up by regime"]=big[big.z>0].groupby("trreg").apply(summ)
    out["big down by regime"]=big[big.z<0].groupby("trreg").apply(summ)
    out["all by regime"]=d.groupby("trreg").apply(summ)
    # corr of signed z with ex per regime
    cr={}
    for k,g in d.groupby("trreg"):
        if len(g)>30:
            rr,p=stats.pearsonr(g["z"],g["ex"]); cr[k]=(len(g),round(rr,3),round(p,4))
    out["corr signed z vs ex by regime"]=pd.DataFrame(cr,index=["n","r","p"]).T
    d["r20b"]=pd.qcut(d["r20p"],5)
    out["by prior 20d ret quintile"]=d.groupby("r20b").apply(summ)
    d["r5b"]=pd.qcut(d["r5p"],5)
    out["by prior 5d ret quintile"]=d.groupby("r5b").apply(summ)
    d["sdb"]=pd.qcut(d.groupby("coin")["sd"].rank(pct=True),4)
    out["by vol level quartile (within coin)"]=d.groupby("sdb").apply(summ)
    out["by weekday"]=d.groupby("wd").apply(summ)
    out["by window"]=d.groupby("w").apply(summ)
    # book daily by regime
    dd=[]
    for coin,ws in data["days"].items():
        for w,x in ws.items():
            b=data["bars"][coin][w]
            x=x.copy(); x["trend"]=b["regime_trend"].values[:len(x)] if len(b)==len(x) else np.nan
            x["agit"]=b["regime_agitation"].values[:len(x)] if len(b)==len(x) else np.nan
            x["nb"]=x["book_return"].shift(-1); x["nc"]=x["coin_return"].shift(-1)
            dd.append(x)
    dd=pd.concat(dd).dropna(subset=["nb"])
    dd["reg"]=dd["trend"].astype(str)+"_"+dd["agit"].astype(str)
    out["book next-day by regime"]=dd.groupby("reg").agg(n=("nb","size"),book=("nb","mean"),coin=("nc","mean"))
    return out
