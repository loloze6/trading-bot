def explore(data):
    import numpy as np, pandas as pd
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
            d=pd.DataFrame(index=b.index)
            d["coin"]=coin; d["w"]=w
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
            d["pos"]=(np.arange(len(b))%3)==0
            d["reg"]=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")).values
            d["alloc"]=b["postRebalance_current_allocation"].astype(float).values
            d["fc"]=b["forecast"].astype(float).values
            d["wd"]=d["ts"].dt.weekday
            d["day"]=d["ts"].dt.floor("D")
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    R=D[D["reg"]].dropna(subset=["n1"])
    def ct(sub,col="n1"):
        sub=sub.dropna(subset=[col])
        if len(sub)<3: return np.nan,np.nan,len(sub),0
        m=sub[col].mean()
        gd=(sub[col]-m).groupby(sub["day"]).sum()
        se=np.sqrt((gd**2).sum())/len(sub)
        return m,(m/se if se>0 else np.nan),len(sub),sub["day"].nunique()
    out={}
    m,t,n,nd=ct(R)
    out["regime all"]=pd.Series({"n":n,"days":nd,"mean_n1":m,"t":t})
    for f in ["fc","r0","rngrel","clv","r5","r20","dd20","volrel","vol20","gap","downstreak"]:
        try:
            s=R.dropna(subset=[f])
            if f=="fc": s=s[s["fc"]>0]
            q=pd.qcut(s[f].rank(method="first"),5,labels=False)
            s3=s[s["pos"]].dropna(subset=["n3"])
            q3=pd.qcut(s3[f].rank(method="first"),5,labels=False)
            res=[]
            for k in range(5):
                x=s[q==k]; m,t,n,nd=ct(x)
                y=s3[q3==k]; m3,t3,n3,_=ct(y,"n3")
                res.append({"q":k,"fmean":x[f].mean(),"n1":m,"t":t,"n":n,"n3":m3,"t3":t3,"n_3":n3})
            out[f]=pd.DataFrame(res).round(4)
        except Exception as e:
            out[f]=str(e)[:80]
    try:
        F=R[R["r0"]<0].dropna(subset=["rngrel","clv"])
        F=F.assign(big=F["r0"]<F["r0"].median(),wide=F["rngrel"]>F["rngrel"].median(),low=F["clv"]<F["clv"].median())
        res=[]
        for (a,bb),x in F.groupby(["big","wide"]):
            m,t,n,nd=ct(x); res.append({"bigfall":a,"wide":bb,"n1":m,"t":t,"n":n})
        out["falls big x wide"]=pd.DataFrame(res).round(4)
        res=[]
        for (a,bb),x in F.groupby(["wide","low"]):
            m,t,n,nd=ct(x); res.append({"wide":a,"lowclose":bb,"n1":m,"t":t,"n":n})
        out["falls wide x lowclose"]=pd.DataFrame(res).round(4)
        U=R[R["r0"]>0].dropna(subset=["rngrel"])
        q=pd.qcut(U["rngrel"].rank(method="first"),3,labels=False)
        res=[]
        for k in range(3):
            m,t,n,nd=ct(U[q==k]); res.append({"q_up_rng":k,"n1":m,"t":t,"n":n})
        out["up days by width"]=pd.DataFrame(res).round(4)
    except Exception as e:
        out["cross"]=str(e)[:80]
    res=[]
    for k in range(7):
        m,t,n,nd=ct(R[R["wd"]==k]); res.append({"wd":k,"n1":m,"t":t,"n":n})
    out["weekday"]=pd.DataFrame(res).round(4)
    res=[]
    for w,x in R.groupby("w"):
        m,t,n,nd=ct(x); res.append({"w":w,"n1":m,"t":t,"n":n})
    out["by window"]=pd.DataFrame(res).round(4)
    res=[]
    for lab,x in [("held",R[R["alloc"]>0]),("flat",R[R["alloc"]<=0])]:
        m,t,n,nd=ct(x); res.append({"g":lab,"n1":m,"t":t,"n":n})
    out["held vs flat"]=pd.DataFrame(res).round(4)
    return out
