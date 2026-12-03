def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); hi=b["high"].astype(float); lo=b["low"].astype(float)
            hh=hi.rolling(3).max(); ll=lo.rolling(3).min()
            rng=(hh-ll)/c
            sd=c.pct_change().rolling(20).std()
            ratio=rng/sd
            loc=(c-(hh+ll)/2)/(hh-ll)
            for h in (1,3,5,10):
                b[f"f{h}"]=c.shift(-h)/c-1
            b["ratio"]=ratio; b["loc"]=loc
            g=b.iloc[::H].copy()
            g["coin"]=coin; g["win"]=w
            g["year"]=pd.to_datetime(g["timestamp"]).dt.year
            g["ra"]=(g["regime_trend"]=="rising")&(g["regime_agitation"]=="agitated")
            rows.append(g)
    G=pd.concat(rows)
    G=G.dropna(subset=["f5"])
    means=G.groupby("coin")["f5"].mean()
    G["ex5"]=G["f5"]-G["coin"].map(means)
    for h in (1,3,10):
        G[f"ex{h}"]=G[f"f{h}"]-G["coin"].map(G.groupby("coin")[f"f{h}"].mean())
    out={}
    A=G[G["forecast"]>0].copy()
    def sl(d,y="ex5",x="forecast"):
        d=d.dropna(subset=[y,x])
        if len(d)<8: return pd.Series({"n":len(d)})
        r=stats.linregress(d[x],d[y])
        return pd.Series({"n":len(d),"slope_t":r.slope/r.stderr,"mean_ex":d[y].mean(),"t_mean":stats.ttest_1samp(d[y],0).statistic})
    out["active_all"]=sl(A)
    out["active_by_coin"]=A.groupby("coin").apply(sl)
    out["active_by_year"]=A.groupby("year").apply(sl)
    A["q"]=pd.qcut(A["forecast"],4,labels=False,duplicates="drop")
    out["active_by_fc_quartile"]=A.groupby("q").agg(n=("ex5","size"),fc=("forecast","mean"),ex5=("ex5","mean"),f5=("f5","mean"),ex1=("ex1","mean"),ex3=("ex3","mean"),ex10=("ex10","mean"))
    out["active_other_horizons"]=pd.DataFrame({h:sl(A,y=f"ex{h}") for h in ("ex1","ex3","ex10")}).T
    R=G[G["ra"]].dropna(subset=["ratio","loc"]).copy()
    R["low"]=R["loc"]<0
    out["ra_by_half"]=R.groupby("low").apply(lambda d: sl(d,x="ratio"))
    R["rq"]=R.groupby("low")["ratio"].transform(lambda s: pd.qcut(s,4,labels=False,duplicates="drop"))
    out["ra_half_ratioQ"]=R.groupby(["low","rq"]).agg(n=("ex5","size"),ratio=("ratio","mean"),ex5=("ex5","mean"),ex10=("ex10","mean"))
    out["ra_all_ratio"]=sl(R,x="ratio")
    out["coin_mean5"]=means
    return out
