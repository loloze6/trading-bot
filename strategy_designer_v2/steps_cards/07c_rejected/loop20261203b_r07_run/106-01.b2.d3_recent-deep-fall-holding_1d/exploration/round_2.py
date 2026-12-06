def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r1=c.pct_change()
            b["r1"]=r1
            for L in [5,10,20]:
                hi=b["high"].rolling(L).max(); lo=b["low"].rolling(L).min()
                b[f"rpos{L}"]=(c-lo)/(hi-lo)
            b["ret3"]=c/c.shift(3)-1
            b["ret5"]=c/c.shift(5)-1
            b["inreg"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            for h in [1,2,3,5,10]:
                b[f"f{h}"]=c.shift(-h)/c-1
            b["pos"]=np.arange(len(b)); b["coin"]=coin; b["w"]=w
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    d=pd.concat(rows)
    out={}
    def clt(x,y,days):
        X=np.column_stack([np.ones(len(x)),x]); beta=np.linalg.lstsq(X,y,rcond=None)[0]
        e=y-X@beta; XtXi=np.linalg.inv(X.T@X)
        S=np.zeros((2,2))
        for dd in np.unique(days):
            m=days==dd; s=X[m].T@e[m]; S+=np.outer(s,s)
        V=XtXi@S@XtXi
        return beta[1]/np.sqrt(V[1,1])
    summ=[]
    grids={}
    for h in [1,2,3,5,10]:
        g=d[d.pos%h==0].copy()
        drift=g.groupby("coin")[f"f{h}"].mean()
        g["ex"]=g[f"f{h}"]-g.coin.map(drift)
        g=g[g.inreg].dropna(subset=["ex","rpos10","rpos20","rpos5","ret5","r1"])
        grids[h]=g
        dn=g[g.r1<0]; up=g[g.r1>0]
        for nm,sub in [("all",g),("down",dn),("up",up)]:
            for x in ["rpos5","rpos10","rpos20","ret5"]:
                xx=-sub[x].values
                t=clt(xx,sub.ex.values,sub.day.values.astype("int64"))
                summ.append({"h":h,"sub":nm,"x":"-"+x,"n":len(sub),"days":sub.day.nunique(),"slope_t_cl":t,"corr":np.corrcoef(xx,sub.ex)[0,1]})
            # down-day size grading
        t=clt(-dn.r1.values,dn.ex.values,dn.day.values.astype("int64"))
        summ.append({"h":h,"sub":"down","x":"-r1","n":len(dn),"days":dn.day.nunique(),"slope_t_cl":t,"corr":np.corrcoef(-dn.r1,dn.ex)[0,1]})
    out["summary"]=pd.DataFrame(summ)
    for h in [1,3]:
        g=grids[h]; dn=g[g.r1<0].copy()
        dn["q"]=pd.qcut(dn.rpos10,3,labels=["low","mid","high"])
        out[f"h{h} down by rpos10 tercile"]=dn.groupby("q").ex.agg(["count","mean","std"])
        out[f"h{h} down by coin corr"]=dn.groupby("coin").apply(lambda s: pd.Series({"n":len(s),"corr_lowpos":np.corrcoef(-s.rpos10,s.ex)[0,1],"mean":s.ex.mean()}))
        out[f"h{h} down by year corr"]=dn.groupby("year").apply(lambda s: pd.Series({"n":len(s),"corr_lowpos":np.corrcoef(-s.rpos10,s.ex)[0,1] if len(s)>2 else np.nan,"mean":s.ex.mean()}))
    # all regimes, down days, h3 for comparison
    g=d[d.pos%3==0].copy(); drift=g.groupby("coin")["f3"].mean(); g["ex"]=g.f3-g.coin.map(drift)
    g=g.dropna(subset=["ex","rpos10","r1"]); g=g[g.r1<0]
    g["reg"]=g.regime_trend+"_"+g.regime_agitation
    out["h3 down by regime corr"]=g.groupby("reg").apply(lambda s: pd.Series({"n":len(s),"corr_lowpos":np.corrcoef(-s.rpos10,s.ex)[0,1],"mean":s.ex.mean()}))
    return out
