def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]
            f={}
            for L in (10,20,40):
                f[f"dhi{L}"]=c/b["high"].rolling(L).max()-1
            f["vol20"]=c.pct_change().rolling(20).std()
            f["r1"]=c.pct_change()
            f["r3"]=c.pct_change(3)
            d=pd.DataFrame(f)
            d["dhi20s"]=d["dhi20"]/(d["vol20"]*np.sqrt(20))
            d["coin"]=coin; d["w"]=w
            ts=pd.to_datetime(b["timestamp"])
            d["day"]=ts.dt.floor("D"); d["year"]=ts.dt.year; d["wd"]=ts.dt.weekday
            d["rc"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            for h in (2,3,5,10):
                d[f"f{h}"]=c.shift(-h)/c-1
                d[f"g{h}"]=(np.arange(len(b))%h==0)
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    def clus_t(x,day):
        s=pd.Series(x.values,index=day.values).groupby(level=0).sum()
        n=len(x); m=x.mean()
        dev=(pd.Series(x.values-m,index=day.values)).groupby(level=0).sum()
        G=len(dev); se=np.sqrt((dev**2).sum()*G/(G-1))/n
        return m/se, G
    out={}
    res=[]; qtab=[]
    for h in (2,3,5,10):
        G=D[D[f"g{h}"]&D[f"f{h}"].notna()].copy()
        drift=G.groupby("coin")[f"f{h}"].mean()
        G["ex"]=G[f"f{h}"]-G["coin"].map(drift)
        R=G[G["rc"]]
        for feat in ["dhi10","dhi20","dhi40","dhi20s","r1","r3"]:
            X=R[[feat,"ex",f"f{h}","day","year","w"]].dropna()
            z=(X[feat]-X[feat].mean())/X[feat].std()
            # graded short signal: weight = -z ; gain = z*ex (positive means lower feat -> lower ex)
            prod=z*X["ex"]
            t,Gd=clus_t(prod,X["day"])
            rho=stats.spearmanr(X[feat],X["ex"])[0]
            res.append([h,feat,len(X),Gd,round(rho,3),round(t,2)])
            if feat=="dhi20" or (feat=="dhi20s" and h==5):
                q=pd.qcut(X[feat].rank(method="first"),5,labels=False)
                g=X.groupby(q).agg(n=("ex","size"),ex=("ex","mean"),raw=(f"f{h}","mean"),feat=(feat,"mean"))
                g["h"]=h; g["f"]=feat
                qtab.append(g.reset_index())
            if feat=="dhi20" and h==5:
                X=X.assign(lo=(z<z.quantile(0.4)))
                out["h5 dhi20 bottom40% by year: n, ex, raw"]=X[X.lo].groupby("year").agg(n=("ex","size"),ex=("ex","mean"),raw=("f5","mean"))
                X=X.assign(half=np.where(X["w"].str[1:].astype(int)<=9,"w1-9","w10-18"))
                out["h5 dhi20 rho by half"]=X.groupby("half").apply(lambda s: pd.Series({"n":len(s),"rho":stats.spearmanr(s["dhi20"],s["ex"])[0]}))
    out["grade t (z*ex, day-clustered), spearman"]=pd.DataFrame(res,columns=["h","feat","n","days","rho","t"])
    out["quintiles"]=pd.concat(qtab).round(4)
    G=D[D["g2"]&D["f2"].notna()].copy()
    drift=G.groupby("coin")["f2"].mean(); G["ex"]=G["f2"]-G["coin"].map(drift)
    R=G[G["rc"]]
    out["h2 weekend (Sat-Sun start) vs rest"]=R.groupby(R["wd"]>=5)["ex"].agg(["count","mean","std"])
    out["h2 weekend welch t"]=float(stats.ttest_ind(R[R.wd>=5]["ex"],R[R.wd<5]["ex"],equal_var=False).statistic)
    return out
