def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
            r=c.pct_change()
            vol=r.rolling(20,min_periods=10).std()
            rng=(h-l).replace(0,np.nan)
            f=pd.DataFrame({
                "coin":coin,"w":w,"pos":np.arange(len(b)),
                "cc":((b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")),
                "r1z":r/vol,
                "clv":(c-l)/rng,
                "ushadow":(h-np.maximum(c,o))/rng,
                "r3z":(c/c.shift(3)-1)/(vol*np.sqrt(3)),
                "r10z":(c/c.shift(10)-1)/(vol*np.sqrt(10)),
                "hi20":(c/h.rolling(20,min_periods=10).max()-1)/vol,
                "lo20":(c/l.rolling(20,min_periods=10).min()-1)/vol,
                "rngz":(rng/c)/( (rng/c).rolling(20,min_periods=10).mean()),
                "volz":np.log(b["volume"]/b["volume"].rolling(20,min_periods=10).mean()),
                "volchg":vol/vol.shift(10)-1,
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "fwd2":c.shift(-2)/c-1,
                "pnl":b["postRebalance_current_allocation"]*(c.shift(-1)/c-1),
                "alloc":b["postRebalance_current_allocation"],
            })
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    g=d[d.pos%2==0].dropna(subset=["fwd2"]).copy()
    drift=g.groupby("coin")["fwd2"].mean()
    usd=g.groupby("coin")["fwd2"].std()
    g["xs"]=-(g["fwd2"]-g["coin"].map(drift))  # short-direction excess
    g["xsn"]=g["xs"]/g["coin"].map(usd)
    cc=g[g.cc]
    out={}
    out["counts"]=pd.Series({"grid_all":len(g),"grid_cc":len(cc),"cc_mean_xs":cc.xs.mean(),
        "cc_t":cc.xs.mean()/cc.xs.std()*np.sqrt(len(cc)),"all_mean_xs":g.xs.mean()})
    out["cc_by_coin"]=cc.groupby("coin")["xs"].agg(["count","mean"])
    out["cc_by_window"]=cc.groupby("w")["xs"].agg(["count","mean"])
    feats=["r1z","clv","ushadow","r3z","r10z","hi20","lo20","rngz","volz","volchg"]
    corr={}
    for fe in feats:
        x=cc[[fe,"xsn"]].dropna()
        if len(x)>20:
            rho,p=stats.spearmanr(x[fe],x["xsn"])
            q=pd.qcut(x[fe].rank(method="first"),5,labels=False)
            m=x.groupby(q)["xsn"].mean()
            top=x[q==4]["xsn"]; bot=x[q==0]["xsn"]
            tt=stats.ttest_ind(top,bot,equal_var=False).statistic
            corr[fe]={"n":len(x),"rho":rho,"p":p,"q1":m.iloc[0],"q3":m.iloc[2],"q5":m.iloc[4],"t_q5_q1":tt}
    out["cc_feature_vs_short_xs_norm"]=pd.DataFrame(corr).T
    up=cc[cc.r1z>0]
    c2={}
    for fe in feats:
        x=up[[fe,"xsn"]].dropna()
        if len(x)>20:
            rho,p=stats.spearmanr(x[fe],x["xsn"]); c2[fe]={"n":len(x),"rho":rho,"p":p}
    out["cc_updays_feature_rho"]=pd.DataFrame(c2).T
    out["cc_weekday"]=cc.groupby("wd")["xsn"].agg(["count","mean"])
    ccd=d[d.cc]
    out["book_pnl_cc_by_coin"]=ccd.groupby("coin")["pnl"].agg(["count","mean","sum"])
    return out
