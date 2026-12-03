def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float); o=b["open"].astype(float)
            r1=c.pct_change()
            sd=r1.rolling(30,min_periods=20).std()
            rng=(h-l)
            loc=np.where(rng>0,(h-c)/rng,np.nan)
            d=pd.DataFrame({"coin":coin,"win":w,"pos":np.arange(len(b)),
                "loc":loc,"rngs":(rng/c)/sd,"rets":r1/sd,"body":np.where(rng>0,(c-o)/rng,np.nan),
                "rc":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year":pd.to_datetime(b["timestamp"]).dt.year})
            for H in [2,3,4]:
                d[f"f{H}"]=c.shift(-H)/c-1
                d[f"g{H}"]=(d["pos"]%H==0)
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    for H in [2,3,4]:
        dr=D[D[f"g{H}"]].groupby("coin")[f"f{H}"].mean()
        D[f"x{H}"]=D[f"f{H}"]-D["coin"].map(dr)
    R=D[D.rc].copy()
    R["hiness"]=1-R["loc"]  # 1 = close at high
    def slope(sub,xcol,H):
        s=sub[sub[f"g{H}"]].dropna(subset=[xcol,f"x{H}"])
        x=s[xcol].values; y=s[f"x{H}"].values
        if len(s)<10: return (np.nan,np.nan,len(s),0)
        xm=x-x.mean(); b=(xm*y).sum()/(xm**2).sum(); a=y.mean()-b*x.mean()
        e=y-a-b*x
        g=pd.Series(xm*e).groupby(s["day"].values).sum()
        G=len(g); v=(g**2).sum()/((xm**2).sum()**2)*G/(G-1)
        return (round(b*100,3),round(b/np.sqrt(v),2),len(s),G)
    out={}
    tab=[]
    for H in [2,3,4]:
        for name,sub in [("all",R)]+[(f"coin {k}",v) for k,v in R.groupby("coin")]+[(f"y{k}",v) for k,v in R.groupby("year")]:
            bb,t,n,G=slope(sub,"hiness",H)
            tab.append({"H":H,"group":name,"slope%":bb,"t":t,"n":n,"days":G})
    out["slope of excess on closeness to high"]=pd.DataFrame(tab)
    tab=[]
    for H in [2,3]:
        for xc in ["rets","rngs","body"]:
            bb,t,n,G=slope(R,xc,H); tab.append({"H":H,"x":xc,"slope%":bb,"t":t,"n":n,"days":G})
        hi=R[R["loc"]<=0.25]
        for xc in ["rets","rngs"]:
            bb,t,n,G=slope(hi,xc,H); tab.append({"H":H,"x":"hiclose:"+xc,"slope%":bb,"t":t,"n":n,"days":G})
    out["other slopes in rc"]=pd.DataFrame(tab)
    R["wide"]=np.where(R["rngs"]>R["rngs"].median(),"wide","narrow")
    R["locq"]=pd.cut(R["loc"],[-0.01,0.25,0.5,0.75,1.01],labels=["top","q2","q3","bottom"])
    res=[]
    for H in [2,3]:
        s=R[R[f"g{H}"]]
        g=s.groupby(["wide","locq"],observed=True)[f"x{H}"]
        m=g.mean();n=g.count();t=m/(g.std()/np.sqrt(n))
        res.append(pd.DataFrame({f"m{H}%":(m*100).round(2),f"t{H}":t.round(2),f"n{H}":n}))
    out["width x location"]=pd.concat(res,axis=1)
    # up day vs down day with top close
    R["up"]=np.where(R["rets"]>0,"up","down")
    res=[]
    for H in [2,3]:
        s=R[R[f"g{H}"]]
        g=s.groupby(["up","locq"],observed=True)[f"x{H}"]
        m=g.mean();n=g.count();t=m/(g.std()/np.sqrt(n))
        res.append(pd.DataFrame({f"m{H}%":(m*100).round(2),f"t{H}":t.round(2),f"n{H}":n}))
    out["day sign x location"]=pd.concat(res,axis=1)
    out["window coverage"]=R.groupby("coin")["win"].nunique()
    return out
