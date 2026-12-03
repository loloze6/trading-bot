def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=5
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r1=c.pct_change()
            b["fwd"]=c.shift(-H)/c-1
            b["fwd1"]=c.shift(-1)/c-1
            b["vol30"]=r1.rolling(30,min_periods=20).std()
            b["r1z"]=r1/b["vol30"]
            hi=c.rolling(14,min_periods=14).max()
            b["depth"]=(c-hi)/hi/b["vol30"]
            fc=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")
            grp=(fc!=fc.shift()).cumsum()
            b["age"]=fc.groupby(grp).cumcount()
            fl=(b["regime_trend"]=="falling")
            g2=(fl!=fl.shift()).cumsum()
            b["fage"]=fl.groupby(g2).cumcount()
            b["fc"]=fc
            b["pos"]=np.arange(len(b))
            b["coin"]=coin; b["win"]=w
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["alloc"]=b["postRebalance_current_allocation"].astype(float)
            b["gain1"]=b["alloc"]*b["fwd1"]
            rows.append(b)
    df=pd.concat(rows,ignore_index=True)
    drift=df[df.pos%H==0].groupby("coin")["fwd"].mean()
    df["ex"]=df["fwd"]-df["coin"].map(drift)
    out={}
    def tday(s):
        d=s.groupby("day")["ex"].sum()
        return len(d), s.ex.mean(), d.mean()/(d.std(ddof=1)/np.sqrt(len(d))) if len(d)>2 else np.nan
    # several grid offsets for robustness
    res=[]
    for off in range(H):
        g=df[((df.pos-off)%H==0)&df.fc].dropna(subset=["ex"]).copy()
        g["b"]=pd.cut(g["age"],[-1,14,40,1000],labels=["0-14","15-40","41+"])
        for k,s in g.groupby("b",observed=True):
            n,m,t=tday(s); res.append((off,k,n,m,t))
        sp=stats.spearmanr(g.age,g.ex)
        res.append((off,"spearman",len(g),sp.correlation,sp.pvalue))
    out["age_by_offset"]=pd.DataFrame(res,columns=["off","bucket","ndays","mean_ex","t_or_p"])
    g=df[(df.pos%H==0)&df.fc].dropna(subset=["ex"]).copy()
    # by window
    out["age_spearman_by_win"]=g.groupby("win").apply(lambda s: pd.Series({"n":len(s),"rho":stats.spearmanr(s.age,s.ex).correlation if len(s)>4 else np.nan,"agemax":s.age.max()}))
    out["age_spearman_by_coin"]=g.groupby("coin").apply(lambda s: pd.Series({"n":len(s),"rho":stats.spearmanr(s.age,s.ex).correlation if len(s)>4 else np.nan}))
    loo=[]
    for w in g.win.unique():
        s=g[g.win!=w]; loo.append((w,len(s),stats.spearmanr(s.age,s.ex).correlation))
    out["age_loo_win"]=pd.DataFrame(loo,columns=["left_out","n","rho"])
    # falling-trend age (any agitation) within fc cases
    out["fage_spearman"]=pd.Series(stats.spearmanr(g.fage,g.ex)[:2],index=["rho","p"])
    # all overlapping bars, daily next-day by age bucket (book view)
    a=df[df.fc].dropna(subset=["fwd1"]).copy()
    a["b"]=pd.cut(a["age"],[-1,14,40,1000],labels=["0-14","15-40","41+"])
    out["next1_by_age"]=a.groupby("b",observed=True).agg(n=("fwd1","size"),fwd1=("fwd1","mean"),gain1=("gain1","mean"),alloc=("alloc","mean"))
    # depth within age buckets
    g["ab"]=pd.cut(g["age"],[-1,14,40,1000],labels=["0-14","15-40","41+"])
    out["depth_within_age"]=g.groupby("ab",observed=True).apply(lambda s: pd.Series({"n":len(s),"rho_depth":stats.spearmanr(s.depth,s.ex).correlation,"rho_r1z":stats.spearmanr(s.r1z,s.ex).correlation}))
    # r1z robustness across offsets
    rr=[]
    for off in range(H):
        s=df[((df.pos-off)%H==0)&df.fc].dropna(subset=["ex","r1z"])
        sp=stats.spearmanr(s.r1z,s.ex); rr.append((off,len(s),sp.correlation,sp.pvalue))
    out["r1z_by_offset"]=pd.DataFrame(rr,columns=["off","n","rho","p"])
    return out
