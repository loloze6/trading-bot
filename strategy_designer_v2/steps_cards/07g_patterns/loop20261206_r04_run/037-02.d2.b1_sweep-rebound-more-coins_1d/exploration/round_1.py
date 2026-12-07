def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].astype(float)
            allr.append((c.shift(-1)/c-1).dropna())
        drift[coin]=pd.concat(allr).mean()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float);h=b["high"].astype(float);l=b["low"].astype(float);o=b["open"].astype(float)
            v=b["volume"].astype(float)
            pc=c.shift(1)
            d=pd.DataFrame({"coin":coin,"w":w})
            d["ts"]=pd.to_datetime(b["timestamp"])
            d["r0"]=c/pc-1
            d["rng"]=(h-l)/pc
            d["rngrel"]=d["rng"]/d["rng"].rolling(20).mean().shift(1)
            d["clv"]=(c-l)/(h-l).replace(0,np.nan)
            d["r5"]=c/c.shift(5)-1
            d["r20"]=c/c.shift(20)-1
            d["dd20"]=c/c.rolling(20).max()-1
            d["volrel"]=v/v.rolling(20).mean().shift(1)
            d["vol20"]=d["r0"].rolling(20).std()
            d["gap"]=o/pc-1
            dn=(d["r0"]<0).astype(int)
            d["downstreak"]=dn.groupby((dn==0).cumsum()).cumsum()
            d["n1"]=c.shift(-1)/c-1-drift[coin]
            d["n3"]=c.shift(-3)/c-1-3*drift[coin]
            d["pos"]=b.index%3==0
            d["reg"]=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")
            d["alloc"]=b["postRebalance_current_allocation"].astype(float)
            d["fc"]=b["forecast"].astype(float)
            d["wd"]=d["ts"].dt.weekday
            d["day"]=d["ts"].dt.floor("D")
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    R=D[D["reg"]].dropna(subset=["n1"])
    def ct(sub,col="n1"):
        g=sub.groupby("day")[col].sum()
        n=sub.groupby("day")[col].size()
        m=sub[col].mean()
        dev=sub[col]-m
        gd=dev.groupby(sub["day"]).sum()
        se=np.sqrt((gd**2).sum())/len(sub) if len(sub)>1 else np.nan
        return m, m/se if se>0 else np.nan, len(sub), sub["day"].nunique()
    out={}
    out["regime n, mean n1"]=pd.Series({"n":len(R),"mean_n1":R["n1"].mean(),"t":ct(R)[1]})
    for f in ["r0","rngrel","clv","r5","r20","dd20","volrel","vol20","gap","downstreak"]:
        s=R.dropna(subset=[f])
        try: q=pd.qcut(s[f].rank(method="first"),5,labels=False)
        except Exception: continue
        res=[]
        for k in range(5):
            x=s[q==k]; m,t,n,nd=ct(x)
            res.append({"q":k,"fmean":x[f].mean(),"n1":m,"t":t,"n":n})
        # 3d non-overlap
        s3=s[s["pos"]].dropna(subset=["n3"]); q3=pd.qcut(s3[f].rank(method="first"),5,labels=False)
        for k in range(5):
            x=s3[q3==k]; m,t,n,nd=ct(x,"n3"); res[k]["n3"]=m; res[k]["t3"]=t; res[k]["n_3"]=n
        out[f]=pd.DataFrame(res).round(4)
    res=[]
    for k in range(7):
        x=R[R["wd"]==k]; m,t,n,nd=ct(x); res.append({"wd":k,"n1":m,"t":t,"n":n})
    out["weekday"]=pd.DataFrame(res).round(4)
    res=[]
    for w,x in R.groupby("w"):
        m,t,n,nd=ct(x); res.append({"w":w,"n1":m,"t":t,"n":n})
    out["by window"]=pd.DataFrame(res).round(4)
    # in position vs not
    res=[]
    for lab,x in [("pos>0",R[R["alloc"]>0]),("flat",R[R["alloc"]<=0])]:
        m,t,n,nd=ct(x); res.append({"g":lab,"n1":m,"t":t,"n":n})
    out["held vs flat"]=pd.DataFrame(res).round(4)
    return out
