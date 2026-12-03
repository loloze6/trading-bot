def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); o=b["open"].astype(float)
            h=b["high"].astype(float); l=b["low"].astype(float)
            r1=c.pct_change()
            sd30=r1.rolling(30,min_periods=20).std()
            rng=((h-l)/c)/sd30
            f=pd.DataFrame({
                "coin":coin,"win":w,
                "ts":pd.to_datetime(b["timestamp"]),
                "ra":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated"),
                "rng":rng,
                "rng3":(((h.rolling(3).max()-l.rolling(3).min())/c)/(sd30*np.sqrt(3))),
                "absr1":r1.abs()/sd30,
                "r1s":r1/sd30,
                "body":((c-o)/c)/sd30,
                "wickdn":((np.minimum(o,c)-l)/c)/sd30,
                "wickup":((h-np.maximum(o,c))/c)/sd30,
                "vol30":sd30,
                "fwd3":c.shift(-3)/c-1,
                "fwd5":c.shift(-5)/c-1,
                "fwd1":c.shift(-1)/c-1,
                "pos":np.arange(len(b)),
            })
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    out={}
    for hh in [1,3,5]:
        drift=d[d.pos%hh==0].groupby("coin")[f"fwd{hh}"].mean()
        g=d[(d.pos%hh==0)&d.ra].copy()
        g["ex"]=g[f"fwd{hh}"]-g.coin.map(drift)
        g=g.dropna(subset=["ex","rng"])
        g["day"]=g.ts.dt.floor("D")
        # regression slope with day-clustered t
        res={}
        for feat in ["rng","rng3","absr1","r1s","body","wickdn","wickup","vol30"]:
            gg=g.dropna(subset=[feat])
            x=(gg[feat]-gg[feat].mean())/gg[feat].std()
            y=gg["ex"]
            b1=(x*(y-y.mean())).sum()/(x*x).sum()
            e=(y-y.mean()-b1*x)
            s=(x*e).groupby(gg["day"]).sum()
            D=len(s)
            se=np.sqrt(D/(D-1)*(s**2).sum())/(x*x).sum()
            rho,p=stats.spearmanr(gg[feat],y)
            res[feat]=[round(b1*100,3),round(b1/se,2),round(rho,3),round(p,4),len(gg)]
        out[f"h{hh} slope % per sd, clustered t, rho, p, n"]=pd.DataFrame(res,index=["slope","t","rho","p","n"]).T
    # rng robustness at h3
    drift=d[d.pos%3==0].groupby("coin")["fwd3"].mean()
    g=d[(d.pos%3==0)&d.ra].copy()
    g["ex"]=g["fwd3"]-g.coin.map(drift)
    g=g.dropna(subset=["ex","rng"])
    med=g.rng.median()
    g["hi"]=g.rng>med
    out["h3 ex% rng above/below median by window"]=(g.groupby(["win","hi"])["ex"].agg(["mean","count"]).assign(mean=lambda x:(x["mean"]*100).round(2)))
    out["h3 ex% rng above/below median by coin"]=(g.groupby(["coin","hi"])["ex"].agg(["mean","count"]).assign(mean=lambda x:(x["mean"]*100).round(2)))
    g["up"]=g.r1s>0
    out["h3 ex% rng hi/lo x day up/down"]=(g.groupby(["up","hi"])["ex"].agg(["mean","count"]).assign(mean=lambda x:(x["mean"]*100).round(2)))
    a=g[g.hi].ex; bq=g[~g.hi].ex
    out["h3 welch hi minus lo rng"]=pd.Series({"diff%":round((a.mean()-bq.mean())*100,2),"t":round(stats.ttest_ind(a,bq,equal_var=False).statistic,2),"n_hi":len(a),"n_lo":len(bq)})
    # other grid offsets for robustness
    rr={}
    for off in [0,1,2]:
        gg=d[((d.pos-off)%3==0)&d.ra].copy()
        gg["ex"]=gg["fwd3"]-gg.coin.map(drift)
        gg=gg.dropna(subset=["ex","rng"])
        rho,p=stats.spearmanr(gg.rng,gg.ex)
        q=pd.qcut(gg.rng.rank(method="first"),5,labels=False)
        rr[off]=list((gg.groupby(q)["ex"].mean()*100).round(2).values)+[round(rho,3),round(p,4),len(gg)]
    out["h3 rng quintiles by grid offset"]=pd.DataFrame(rr,index=["q1","q2","q3","q4","q5","rho","p","n"]).T
    # book: mean book return on RA days by prev-day rng quintile
    return out
