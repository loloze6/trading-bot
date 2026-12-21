def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            f=pd.to_numeric(b["funding_rate"],errors="coerce")
            base=f.shift(1).rolling(90,min_periods=23).mean()
            dev=f-base
            f3=f.rolling(3).mean()
            dev3=f3-base
            c=b["close"].values
            past10=pd.Series(c).pct_change(10)
            for h in [3,5,10]:
                for i in range(0,len(b)-h,h):
                    rows.append(dict(coin=coin,h=h,day=str(b["timestamp"].iloc[i])[:10],
                        dev=dev.iloc[i],dev3=dev3.iloc[i],fr=f.iloc[i],p10=past10.iloc[i],
                        r=c[i+h]/c[i]-1,trend=b["regime_trend"].iloc[i]))
    d=pd.DataFrame(rows).dropna(subset=["dev","r"])
    d["ex"]=d["r"]-d.groupby(["coin","h"])["r"].transform("mean")
    # rank within coin
    d["q"]=d.groupby(["coin","h"])["dev"].rank(pct=True)
    d["fq"]=d.groupby(["coin","h"])["fr"].rank(pct=True)
    def slope(x,col):
        x=x.dropna(subset=[col])
        if len(x)<30: return (np.nan,np.nan,len(x))
        X=x[col]-x[col].mean(); y=x["ex"]-x["ex"].mean()
        bt=(X*y).sum()/(X*X).sum(); e=y-bt*X
        g=(X*e).groupby(x["day"]).sum()
        se=np.sqrt((g**2).sum())/(X*X).sum()
        return bt,bt/se,len(x)
    def tday(x):
        g=x.groupby("day")["ex"].sum(); n=len(x); m=x["ex"].mean()
        se=np.sqrt(((g-m*x.groupby("day").size())**2).sum())/n
        return m,m/se if se>0 else np.nan,n
    out={}
    res={}
    for h in [3,5,10]:
        x=d[d.h==h]
        for col in ["q","fq","dev3"]:
            res[(h,col)]=slope(x,col)
    out["slopes rank dev / rank level / 3d dev"]=pd.DataFrame(res,index=["slope","t","n"]).T
    r=[]
    for h in [3,5,10]:
        x=d[d.h==h]
        x=x.assign(b=pd.cut(x["q"],[0,0.2,0.4,0.6,0.8,1.0]))
        for k,y in x.groupby("b",observed=True):
            m,t,n=tday(y); r.append(dict(h=h,q=str(k),mean_ex=m,t=t,n=n))
    out["dev quintile within coin"]=pd.DataFrame(r)
    r=[]
    for h in [3,5,10]:
        x=d[d.h==h]
        x=x.assign(b=pd.cut(x["fq"],[0,0.2,0.4,0.6,0.8,1.0]))
        for k,y in x.groupby("b",observed=True):
            m,t,n=tday(y); r.append(dict(h=h,q=str(k),mean_ex=m,t=t,n=n))
    out["level quintile within coin"]=pd.DataFrame(r)
    # high funding after run up
    x=d[(d.h==5)].dropna(subset=["p10"])
    x=x.assign(up=x.p10>0)
    out["slope q h5 by past10 sign"]=pd.DataFrame({k:slope(y,"q") for k,y in x.groupby("up")},index=["slope","t","n"]).T
    out["slope q h5 by trend"]=pd.DataFrame({k:slope(y,"q") for k,y in x.groupby("trend")},index=["slope","t","n"]).T
    return out
