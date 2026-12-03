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
            b["ratio"]=rng/sd
            b["loc"]=(c-(hh+ll)/2)/(hh-ll)
            b["r1d"]=((hi-lo)/c)/sd
            for h in (1,3,5,10):
                b[f"f{h}"]=c.shift(-h)/c-1
            g=b.iloc[::H].copy()
            g["coin"]=coin; g["win"]=w
            g["year"]=pd.to_datetime(g["timestamp"]).dt.year
            g["ra"]=(g["regime_trend"]=="rising")&(g["regime_agitation"]=="agitated")
            rows.append(g)
    G=pd.concat(rows)
    for h in (1,3,5,10):
        G[f"ex{h}"]=G[f"f{h}"]-G["coin"].map(G.groupby("coin")[f"f{h}"].mean())
    G=G.dropna(subset=["f5"])
    out={}
    def sl(d,y="ex5",x="forecast"):
        d=d.dropna(subset=[y,x])
        if len(d)<8: return pd.Series({"n":float(len(d))})
        r=stats.linregress(d[x],d[y])
        return pd.Series({"n":float(len(d)),"slope_t":r.slope/r.stderr,"mean_ex":d[y].mean(),"t_mean":stats.ttest_1samp(d[y],0).statistic})
    A=G[G["forecast"]>0].copy()
    out["active_all"]=sl(A)
    out["active_by_coin"]=A.groupby("coin").apply(sl)
    out["active_by_year"]=A.groupby("year").apply(sl)
    out["active_by_window"]=A.groupby("win").apply(sl)
    A["q"]=pd.qcut(A["forecast"],4,labels=False,duplicates="drop")
    out["active_by_fc_quartile"]=A.groupby("q").agg(n=("ex5","size"),fc=("forecast","mean"),ex5=("ex5","mean"),f5=("f5","mean"),ex1=("ex1","mean"),ex3=("ex3","mean"),ex10=("ex10","mean"))
    out["active_other_horizons"]=pd.DataFrame({y:sl(A,y=y) for y in ("ex1","ex3","ex10")}).T
    R=G[G["ra"]].dropna(subset=["ratio","loc"]).copy()
    R["low"]=R["loc"]<0
    out["ra_by_half_ratio_ex5"]=R.groupby("low").apply(lambda d: sl(d,x="ratio"))
    out["ra_by_half_ratio_ex10"]=R.groupby("low").apply(lambda d: sl(d,y="ex10",x="ratio"))
    out["ra_by_half_ratio_ex3"]=R.groupby("low").apply(lambda d: sl(d,y="ex3",x="ratio"))
    R["rq"]=R.groupby("low")["ratio"].transform(lambda s: pd.qcut(s,4,labels=False,duplicates="drop"))
    out["ra_half_ratioQ"]=R.groupby(["low","rq"]).agg(n=("ex5","size"),ratio=("ratio","mean"),ex3=("ex3","mean"),ex5=("ex5","mean"),ex10=("ex10","mean"))
    out["ra_all_ratio_ex5"]=sl(R,x="ratio")
    out["ra_all_ratio_ex10"]=sl(R,y="ex10",x="ratio")
    out["ra_all_r1d_ex5"]=sl(R,x="r1d")
    out["ra_all_loc_ex5"]=sl(R,x="loc")
    out["ra_by_coin_ratio"]=R.groupby("coin").apply(lambda d: sl(d,x="ratio"))
    out["ra_by_year_ratio"]=R.groupby("year").apply(lambda d: sl(d,x="ratio"))
    return out
