def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[1,3,5,10]
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        allr={h:[] for h in H}
        for w,b in ws.items():
            c=b["close"].values
            for h in H:
                idx=np.arange(0,len(c)-h,h)
                allr[h]+=list(c[idx+h]/c[idx]-1)
        drift[coin]={h:np.mean(allr[h]) if allr[h] else np.nan for h in H}
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; hi=b["high"].rolling(20).max(); lo=b["low"].rolling(20).min()
            rng=hi-lo
            fall=(c.shift(1)-c).clip(lower=0)/rng
            pos=(c-lo)/rng
            ret1=c/c.shift(1)-1
            ret5p=c/c.shift(5)-1
            n=len(b)
            for i in range(0,n,3):
                if b.loc[i,"regime_trend"]!="choppy" or b.loc[i,"regime_agitation"]!="agitated": continue
                if pd.isna(rng[i]) or pd.isna(ret1[i]): continue
                r={"coin":coin,"win":w,"year":pd.Timestamp(b.loc[i,"timestamp"]).year,
                   "day":str(pd.Timestamp(b.loc[i,"timestamp"]).date()),
                   "fall":fall[i],"pos":pos[i],"down":ret1[i]<0,"ret1":ret1[i],"ret5p":ret5p[i]}
                for h in H:
                    r[f"x{h}"]=(c[i+h]/c[i]-1-drift[coin][h]) if i+h<n else np.nan
                    r[f"t{h}"]=(c[i+h]/c[i]-1) if i+h<n else np.nan
                rows.append(r)
    d=pd.DataFrame(rows)
    out={}
    def summ(g):
        res={}
        for h in H:
            x=g[f"x{h}"].dropna()
            res[f"x{h}_mean%"]=100*x.mean(); res[f"x{h}_t"]=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan
        res["n"]=len(g); return pd.Series(res)
    dn=d[d.down].copy()
    dn["fallq"]=pd.qcut(dn["fall"],5,labels=False,duplicates="drop")
    out["down by fall quintile"]=dn.groupby("fallq").apply(summ)
    d["posq"]=pd.qcut(d["pos"],5,labels=False,duplicates="drop")
    out["down by pos quintile"]=d[d.down].groupby("posq").apply(summ)
    out["up by pos quintile"]=d[~d.down].groupby("posq").apply(summ)
    out["down vs up"]=d.groupby("down").apply(summ)
    out["down by coin"]=dn.groupby("coin").apply(summ)
    out["down by year"]=dn.groupby("year").apply(summ)
    d["r5q"]=pd.qcut(d["ret5p"],5,labels=False,duplicates="drop")
    out["all by prior5d ret quintile"]=d.groupby("r5q").apply(summ)
    out["corr fall vs x3,x5 (down)"]=pd.Series({"x3":dn[["fall","x3"]].corr().iloc[0,1],"x5":dn[["fall","x5"]].corr().iloc[0,1],"pos_x3":dn[["pos","x3"]].corr().iloc[0,1],"pos_x5":dn[["pos","x5"]].corr().iloc[0,1]})
    return out
