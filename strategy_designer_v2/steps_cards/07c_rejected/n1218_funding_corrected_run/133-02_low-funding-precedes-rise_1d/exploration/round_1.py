def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            f=pd.to_numeric(b["funding_rate"],errors="coerce")
            base=f.shift(1).rolling(90,min_periods=23).mean()
            dev=f-base
            sd=dev.rolling(91,min_periods=23).std()
            z=(dev-dev.rolling(91,min_periods=23).mean())/sd
            c=b["close"].values
            for h in [1,3,5,10,20]:
                for i in range(0,len(b)-h,h):
                    rows.append(dict(coin=coin,w=w,h=h,day=str(b["timestamp"].iloc[i])[:10],
                        year=str(b["timestamp"].iloc[i])[:4],z=z.iloc[i],fr=f.iloc[i],
                        r=c[i+h]/c[i]-1,trend=b["regime_trend"].iloc[i],ag=b["regime_agitation"].iloc[i]))
    d=pd.DataFrame(rows).dropna(subset=["z","r"])
    d["ex"]=d["r"]-d.groupby(["coin","h"])["r"].transform("mean")
    def tday(x,col="ex"):
        g=x.groupby("day")[col].sum()
        n=len(x); m=x[col].mean()
        se=np.sqrt((g-g.mean()*0).pow(2).sum())/n if n>1 else np.nan
        return m, (m/se if se>0 else np.nan), n
    def slope(x):
        if len(x)<30: return (np.nan,np.nan,len(x))
        X=x["z"]-x["z"].mean(); y=x["ex"]-x["ex"].mean()
        bta=(X*y).sum()/(X*X).sum(); e=y-bta*X
        g=(X*e).groupby(x["day"]).sum()
        se=np.sqrt((g**2).sum())/(X*X).sum()
        return bta,bta/se,len(x)
    out={}
    out["slope_by_h (ex on signed z)"]=pd.DataFrame({h:slope(d[d.h==h]) for h in [1,3,5,10,20]},index=["slope","t","n"]).T
    d["zb"]=pd.cut(d["z"],[-99,-1.5,-0.5,0.5,1.5,99])
    res=[]
    for (h,zb),x in d.groupby(["h","zb"],observed=True):
        m,t,n=tday(x); res.append(dict(h=h,zb=str(zb),mean_ex=m,t=t,n=n))
    out["bucket by h"]=pd.DataFrame(res)
    d5=d[d.h==5]
    out["slope h5 by coin"]=pd.DataFrame({k:slope(x) for k,x in d5.groupby("coin")},index=["slope","t","n"]).T
    out["slope h5 by trend"]=pd.DataFrame({k:slope(x) for k,x in d5.groupby("trend")},index=["slope","t","n"]).T
    out["slope h5 by agit"]=pd.DataFrame({k:slope(x) for k,x in d5.groupby("ag")},index=["slope","t","n"]).T
    out["slope h5 by year"]=pd.DataFrame({k:slope(x) for k,x in d5.groupby("year")},index=["slope","t","n"]).T
    out["slope h10 by trend"]=pd.DataFrame({k:slope(x) for k,x in d[d.h==10].groupby("trend")},index=["slope","t","n"]).T
    # raw funding sign
    d["neg"]=d["fr"]<0
    res=[]
    for (h,ng),x in d.groupby(["h","neg"]):
        m,t,n=tday(x); res.append(dict(h=h,neg=ng,mean_ex=m,t=t,n=n))
    out["raw funding negative"]=pd.DataFrame(res)
    out["funding desc"]=d5["fr"].describe()
    return out
