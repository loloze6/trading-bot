def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy()
            b["r1"]=b["close"].shift(-1)/b["close"]-1
            b["r0"]=b["close"]/b["close"].shift(1)-1
            m=b["market_return"].astype(float)
            b["mkt"]=m
            b["mz"]=m/m.abs().shift(1).rolling(30,min_periods=20).mean()
            b["cz"]=b["r0"]/b["r0"].abs().shift(1).rolling(30,min_periods=20).mean()
            b["coin"]=coin; b["w"]=w
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin","w","day","yr","r0","r1","mkt","mz","cz","regime_trend","regime_agitation"]])
    d=pd.concat(rows).dropna(subset=["r1","mz","cz"])
    drift=d.groupby("coin")["r1"].mean()
    d["x"]=d["r1"]-d["coin"].map(drift)
    def tday(g):
        s=g.groupby("day")["x"].sum()
        if len(s)<3: return pd.Series({"n":len(g),"days":len(s),"mean_bps":np.nan,"t":np.nan})
        return pd.Series({"n":len(g),"days":len(s),"mean_bps":g["x"].mean()*1e4,"t":s.mean()/(s.std()/np.sqrt(len(s)))})
    def slope(g,col):
        g=g.dropna(subset=[col,"x"])
        X=np.c_[np.ones(len(g)),g[col].values]
        beta,_,_,_=np.linalg.lstsq(X,g["x"].values,rcond=None)
        e=g["x"].values-X@beta
        XtXi=np.linalg.inv(X.T@X)
        sc=pd.DataFrame(X*e[:,None]).groupby(g["day"].values).sum().values
        V=XtXi@(sc.T@sc)@XtXi
        return beta[1]*1e4, beta[1]/np.sqrt(V[1,1])
    out={}
    sets={"all":d,"choppy":d[d.regime_trend=="choppy"],"agitated":d[d.regime_agitation=="agitated"],
          "falling agitated":d[(d.regime_trend=="falling")&(d.regime_agitation=="agitated")],
          "falling calm":d[(d.regime_trend=="falling")&(d.regime_agitation=="calm")],
          "rising agitated":d[(d.regime_trend=="rising")&(d.regime_agitation=="agitated")]}
    rs=[]
    for k,g in sets.items():
        gd=g[g.mz<0].copy(); gd["nmz"]=-gd["mz"].clip(lower=-4)
        b1,t1=slope(gd,"nmz")
        gu=g[g.mz>0].copy(); gu["pmz"]=g["mz"].clip(upper=4)
        b2,t2=slope(gu,"pmz")
        gc=g[g.cz<0].copy(); gc["ncz"]=-gc["cz"].clip(lower=-4)
        b3,t3=slope(gc,"ncz")
        rs.append(dict(set=k,n_down=len(gd),slope_mktfall_bps=b1,t_mktfall=t1,slope_mktrise_bps=b2,t_mktrise=t2,slope_coinfall_bps=b3,t_coinfall=t3))
    out["slopes by regime"]=pd.DataFrame(rs).set_index("set")
    ch=d[d.regime_trend=="choppy"].copy()
    ch["b"]=pd.cut(ch["mz"],[-99,-2,-1,-0.5,0,0.5,1,2,99])
    out["choppy by market z band"]=ch.groupby("b").apply(tday)
    out["choppy mz<-1 by year"]=ch[ch.mz<-1].groupby("yr").apply(tday)
    # market vs own fall in choppy
    cf=ch[ch.mz<-1].copy()
    cf["own"]=np.where(cf["cz"]<cf["mz"],"coin fell more","coin fell less")
    out["choppy mz<-1 own vs market"]=cf.groupby("own").apply(tday)
    ag=d[d.regime_agitation=="agitated"].copy()
    ag["b"]=pd.cut(ag["mz"],[-99,-2,-1,-0.5,0,0.5,1,2,99])
    out["agitated by market z band"]=ag.groupby("b").apply(tday)
    fc=d[(d.regime_trend=="falling")&(d.regime_agitation=="calm")].copy()
    fc["b"]=pd.cut(fc["mz"],[-99,-1,0,1,2,99])
    out["falling calm by market z band"]=fc.groupby("b").apply(tday)
    out["falling calm mz>1 by year"]=fc[fc.mz>1].groupby("yr").apply(tday)
    return out
