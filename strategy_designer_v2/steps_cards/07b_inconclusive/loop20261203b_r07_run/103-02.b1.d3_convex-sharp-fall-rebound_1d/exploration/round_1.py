def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    allret=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.rolling(90,min_periods=30).std()
            allret.append(r.dropna())
            d=pd.DataFrame({"coin":coin,"win":w,"ret":r,"sf":-r/sd,
                            "f1":c.shift(-1)/c-1,"f2":c.shift(-2)/c-1,"f3":c.shift(-3)/c-1,
                            "fc":b["forecast"],"tr":b["regime_trend"],"ag":b["regime_agitation"],
                            "pos":b["postRebalance_current_allocation"],
                            "year":pd.to_datetime(b["timestamp"]).dt.year,
                            "lowloc":(b["close"]-b["low"])/(b["high"]-b["low"]).replace(0,np.nan),
                            "ts":pd.to_datetime(b["timestamp"]).dt.floor("D")})
            rows.append(d)
    D=pd.concat(rows)
    drift=pd.concat(allret).mean()
    D["x1"]=D["f1"]-drift
    out={"drift":drift}
    def summ(g,col="x1"):
        g=g.dropna(subset=[col])
        if len(g)<3: return pd.Series({"n":len(g)})
        dd=g.groupby("ts")[col].apply(lambda s:(s-g[col].mean()).sum())
        se=np.sqrt((dd**2).sum())/len(g)
        return pd.Series({"n":len(g),"mean%":100*g[col].mean(),"t_day":g[col].mean()/se if se>0 else np.nan,"hit":(g[col]>0).mean()})
    ca=D[(D.tr=="choppy")&(D.ag=="agitated")]
    down=ca[(ca.ret<0)&ca.sf.notna()].copy()
    down["q"]=pd.qcut(down.sf,5,labels=["q1","q2","q3","q4","q5"])
    out["CA down by scaled-fall quintile"]=down.groupby("q").apply(summ)
    out["CA up days"]=summ(ca[ca.ret>0]).to_frame().T
    for k,nm in [("f2","2d"),("f3","3d")]:
        down["x"+nm]=down[k]-drift*int(nm[0])
        out["CA down quintile, "+nm]=down.groupby("q").apply(lambda g:summ(g,"x"+nm))
    top=down[down.q.isin(["q4","q5"])]
    out["CA top 40% by coin"]=top.groupby("coin").apply(summ)
    out["CA top 40% by year"]=top.groupby("year").apply(summ)
    down["lowclose"]=down.lowloc<0.25
    out["CA top40 by close near low"]=top.assign(lc=top.lowloc<0.25).groupby("lc").apply(summ)
    # other regimes, top 40% falls
    other=D[(D.ret<0)&D.sf.notna()].copy()
    other["reg"]=other.tr+"_"+other.ag
    thr=down.sf.quantile(0.6)
    out["sf>CA 60pct by regime"]=other[other.sf>thr].groupby("reg").apply(summ)
    out["corr sf vs x1 CA down"]=stats.spearmanr(down.sf,down.x1,nan_policy="omit")[0]
    return out
