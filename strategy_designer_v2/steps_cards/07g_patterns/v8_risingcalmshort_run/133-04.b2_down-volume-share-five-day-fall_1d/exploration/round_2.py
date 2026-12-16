def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; v=b["volume"]; r1=c.pct_change()
            f=pd.DataFrame({"coin":coin,"win":w,"i":np.arange(len(b)),
                "ret1":r1,"rng":(b["high"]-b["low"])/c,
                "rng10":((b["high"]-b["low"])/c).rolling(10).mean(),
                "dist_hi":c/c.rolling(20).max()-1,
                "dist_hi10":c/c.rolling(10).max()-1,
                "dshare":(v*(r1<0)).rolling(10).sum()/v.rolling(10).sum(),
                "rc":((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values,
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "pos":b["postRebalance_current_allocation"]})
            f["rngrel"]=f["rng"]/f["rng"].rolling(60,min_periods=20).median()
            f["rng10rel"]=f["rng10"]/f["rng"].rolling(120,min_periods=40).median()
            f["d1"]=c.shift(-1)/c-1; f["bookr"]=b["postRebalance_total_value"].pct_change().shift(-1)
            for H in (1,3,5,10):
                f[f"f{H}"]=c.shift(-H)/c-1
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    out={}
    def daytstat(x,col,yc):
        # graded: rank correlation & quintile means, t of top-minus-bottom with per-day summing
        x=x[[col,yc,"day","coin","win"]].dropna().copy()
        x[yc]=x[yc]-x.groupby("coin")[yc].transform("mean")
        x["q"]=pd.qcut(x[col].rank(method="first"),5,labels=False)
        rho,p=stats.spearmanr(x[col],x[yc])
        m=x.groupby("q")[yc].mean()
        bot=x[x.q==0]; dd=bot.groupby("day")[yc].sum()
        tb=bot[yc].mean()/(dd.std(ddof=1)*np.sqrt(len(dd))/len(bot))
        return dict(rho=rho,p=p,**{f"q{k}":m.iloc[k] for k in range(5)},t_q0=tb,n=len(x),days_q0=len(dd))
    res=[]
    for H in (1,3,5,10):
        g=d[d.rc&(d.i%H==0)]
        for col in ["dist_hi","dist_hi10","rng","rngrel","rng10rel","ret1","dshare"]:
            r=daytstat(g,col,f"f{H}"); r.update(feat=col,H=H); res.append(r)
    out["graded features by horizon (rising calm grid, coin-demeaned)"]=pd.DataFrame(res).set_index(["H","feat"]).round(4)
    # stability of dist_hi and rngrel at H=5 by coin / window half
    g=d[d.rc&(d.i%5==0)].dropna(subset=["f5","dist_hi","rngrel"]).copy()
    g["ex"]=g.f5-g.groupby("coin").f5.transform("mean")
    g["wn"]=g.win.str[1:].astype(int)
    g["half"]=np.where(g.wn<=12,"w1-12","w13-18")
    for col in ["dist_hi","rngrel"]:
        out[f"{col}: spearman by coin"]=g.groupby("coin").apply(lambda s: pd.Series({"rho":stats.spearmanr(s[col],s.ex)[0] if len(s)>5 else np.nan,"n":len(s)})).round(3)
        out[f"{col}: spearman by half"]=g.groupby("half").apply(lambda s: pd.Series({"rho":stats.spearmanr(s[col],s.ex)[0],"n":len(s)})).round(3)
    # book: largest gains/losses days, features at entry
    bk=d[d.rc&(d.pos<0)].dropna(subset=["bookr"])
    bk["q"]=pd.qcut(bk.bookr.rank(method="first"),5,labels=False)
    out["book short days: features by book-return quintile"]=bk.groupby("q")[["bookr","dist_hi","rngrel","dshare","ret1"]].mean().round(4)
    return out
