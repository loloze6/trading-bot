def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]; r = c.pct_change()
            up = (c > c.shift(1)).astype(float)
            b["upshare"] = (v*up).rolling(20).sum()/v.rolling(20).sum()
            b["upcount"] = up.rolling(20).mean()
            b["ret20"] = c/c.shift(20)-1
            b["ret10"] = c/c.shift(10)-1
            b["vol20"] = r.rolling(20).std()
            b["ret20s"] = b["ret20"]/(b["vol20"]*np.sqrt(20))
            for h in (3,5,10):
                b[f"f{h}"] = c.shift(-h)/c-1
            b["rc"] = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            b["coin"]=coin; b["win"]=w; b["i"]=np.arange(len(b))
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    d = pd.concat(rows)
    out = {}
    res=[]
    for h in (3,5,10):
        g = d[d.rc & (d.i % h ==0)].dropna(subset=[f"f{h}","upshare","ret20","upcount","ret20s"]).copy()
        g["ex"]=g[f"f{h}"]-g.groupby("coin")[f"f{h}"].transform("mean")
        for xs in (["upshare","ret20"],["upshare","upcount"],["upshare","ret20s"],["ret20s"],["upcount"],["ret10"]):
            X = np.column_stack([np.ones(len(g))]+[(g[x]-g[x].mean())/g[x].std() for x in xs])
            y = g["ex"].values
            beta,_,_,_ = np.linalg.lstsq(X,y,rcond=None)
            e = y-X@beta
            s2 = (e@e)/(len(y)-X.shape[1])
            se = np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
            for k,x in enumerate(xs):
                res.append({"h":h,"model":"+".join(xs),"var":x,"n":len(g),"beta_per_sd":beta[k+1],"t":beta[k+1]/se[k+1]})
    out["multi"]=pd.DataFrame(res)
    # residual upshare (orthogonal to ret20) quintiles at h5
    g = d[d.rc & (d.i%5==0)].dropna(subset=["f5","upshare","ret20"]).copy()
    g["ex"]=g["f5"]-g.groupby("coin")["f5"].transform("mean")
    sl = stats.linregress(g.ret20,g.upshare)
    g["ures"]=g.upshare-(sl.intercept+sl.slope*g.ret20)
    g["q"]=pd.qcut(g.ures,3,labels=False)
    out["resid_upshare_terciles_f5"]=g.groupby("q").agg(n=("ex","size"),ex=("ex","mean"),ret20=("ret20","mean"))
    g["qs"]=pd.qcut(g.ret20,3,labels=False)
    out["ret20_terciles_by_coin_group"]=g.assign(big=g.coin.isin(["BTCUSD","ETHUSD"])).groupby(["big","qs"]).agg(n=("ex","size"),ex=("ex","mean"))
    # ret20 day-clustered t at h5 for top vs bottom tercile
    g["dev"]=g.ex
    top=g[g.qs==2].groupby("day").dev.sum(); bot=g[g.qs==0].groupby("day").dev.sum()
    out["ret20_top_minus_bottom"]=pd.Series({"top_mean":g[g.qs==2].ex.mean(),"bot_mean":g[g.qs==0].ex.mean(),
        "welch_t":stats.ttest_ind(g[g.qs==2].ex,g[g.qs==0].ex,equal_var=False).statistic,"top_days":len(top),"bot_days":len(bot)})
    return out
