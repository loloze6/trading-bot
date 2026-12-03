def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]; drift={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]; v=b["volume"]
            rng=(h-l)/c
            b["rm"]=(h-l)/(h-l).rolling(20).mean()
            b["dayret"]=c/c.shift(1)-1
            b["clv"]=(c-l)/(h-l).replace(0,np.nan)
            b["r5"]=c/c.shift(5)-1
            b["r20"]=c/c.shift(20)-1
            hh=h.rolling(20).max(); ll=l.rolling(20).min()
            b["pos20"]=(c-ll)/(hh-ll).replace(0,np.nan)
            b["volr"]=v/v.rolling(20).mean()
            b["rng5"]=rng.rolling(5).mean()/rng.rolling(20).mean()
            b["fwd"]=c.shift(-H)/c-1
            b["fwd1"]=c.shift(-1)/c-1
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["reg"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            g=b.iloc[::H]
            allr+=list(g["fwd"].dropna())
            g=g[g["reg"]].copy(); g["coin"]=coin; g["w"]=w
            rows.append(g)
            bb=b[b["reg"]].copy(); bb["coin"]=coin; bb["w"]=w
            rows.append(bb.assign(daily=1))
        drift[coin]=np.mean(allr)
    df=pd.concat(rows)
    daily=df[df.get("daily")==1].copy(); grid=df[df.get("daily")!=1].copy()
    grid["ex"]=grid["fwd"]-grid["coin"].map(drift)
    grid=grid.dropna(subset=["ex"])
    out={}
    feats=["rm","dayret","clv","r5","r20","pos20","volr","rng5"]
    res=[]
    for f in feats:
        d=grid.dropna(subset=[f])
        q=pd.qcut(d[f].rank(method="first"),3,labels=False)
        top=d.loc[q==2,"ex"]; bot=d.loc[q==0,"ex"]; mid=d.loc[q==1,"ex"]
        t=stats.ttest_ind(top,bot,equal_var=False)
        rho=stats.spearmanr(d[f],d["ex"])
        res.append([f,len(d),bot.mean(),mid.mean(),top.mean(),t.statistic,rho.correlation,rho.pvalue])
    out["feature_terciles_grid"]=pd.DataFrame(res,columns=["f","n","bot","mid","top","t_top_bot","rho","p"]).round(4)
    out["grid_by_coin"]=grid.groupby("coin")["ex"].agg(["count","mean"]).round(4)
    out["grid_by_window"]=grid.groupby("w")["ex"].agg(["count","mean"]).round(4)
    # rm within day direction
    d=grid.dropna(subset=["rm","dayret"]).copy()
    d["rmhi"]=d["rm"]>d["rm"].median(); d["up"]=d["dayret"]>0
    out["rm_x_dir"]=d.groupby(["up","rmhi"])["ex"].agg(["count","mean"]).round(4)
    # pos20 x r20
    d=grid.dropna(subset=["pos20","r20"]).copy()
    d["p3"]=pd.qcut(d["pos20"].rank(method="first"),3,labels=False)
    out["pos20_terc_r5"]=d.groupby("p3")[["ex","r5","r20"]].mean().round(4)
    daily["ex1"]=daily["fwd1"]-daily["fwd1"].mean()
    out["weekday_daily_fwd1"]=daily.groupby("wd")["fwd1"].agg(["count","mean",lambda x: x.mean()/x.std()*np.sqrt(len(x))]).round(4)
    out["n_grid"]=len(grid)
    return out
