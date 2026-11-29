def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            vol=r.rolling(30,min_periods=20).std()
            r30=c/c.shift(30)-1
            r60=c/c.shift(60)-1
            f3=c.shift(-3)/c-1
            f1=c.shift(-1)/c-1
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            cl=(b["close"]-b["low"])/rng
            ts=pd.to_datetime(b["timestamp"])
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),"r":r,"vol":vol,
                "r30":r30,"r30v":r30/(vol*np.sqrt(30)),"r60":r60,"f3":f3,"f1":f1,"cl":cl,
                "agit":np.where(b["regime"]=="chop","calm","agitated"),
                "wd":ts.dt.weekday,"yr":ts.dt.year})
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    drift=D[D.pos%3==0].groupby("coin")["f3"].mean()
    D["x3"]=D["f3"]-D["coin"].map(drift)
    d1=D.groupby("coin")["f1"].mean()
    D["x1"]=D["f1"]-D["coin"].map(d1)
    G=D[D.pos%3==0].dropna(subset=["x3","r30"]).copy()
    def summ(g,col="x3"):
        x=g[col].dropna(); n=len(x)
        return pd.Series({"n":n,"mean":x.mean(),"t":x.mean()/(x.std()/np.sqrt(n)) if n>2 else np.nan})
    out={}
    G["r30b"]=pd.cut(G["r30"],[-9,-0.3,-0.15,0,0.15,0.3,9])
    out["x3 by agitation x r30b"]=G.groupby(["agit","r30b"],observed=True).apply(summ)
    S=G[(G.r30>-0.3)&(G.r30<=-0.15)]
    out["r30 -30..-15%: by coin"]=S.groupby("coin").apply(summ)
    out["r30 -30..-15%: by year"]=S.groupby("yr").apply(summ)
    out["r30 -30..-15%: by window"]=S.groupby("w").apply(summ)
    G["r30vb"]=pd.qcut(G["r30v"],8)
    out["x3 by r30 in usual moves (octiles)"]=G.groupby("r30vb",observed=True).apply(summ)
    N=G[G.r30<0].dropna(subset=["r30v"])
    out["r30<0 spearman r30v vs x3"]=str(stats.spearmanr(N.r30v,N.x3))
    G2=G.dropna(subset=["r60"]).copy()
    G2["trend"]=np.where(G2.r60>0.1,"rising",np.where(G2.r60<-0.1,"falling","choppy"))
    out["x3 by trend60 x agit"]=G2.groupby(["trend","agit"]).apply(summ)
    D1=D.dropna(subset=["x1"]).copy()
    D1["thfr"]=D1.wd.isin([3,4])
    out["x1 thu/fri vs other by coin"]=D1.groupby(["coin","thfr"]).apply(lambda g:summ(g,"x1"))
    out["x1 thu/fri vs other by year"]=D1.groupby(["yr","thfr"]).apply(lambda g:summ(g,"x1"))
    a=D1[D1.thfr].x1; bb=D1[~D1.thfr].x1
    out["welch thufri minus other"]=str(stats.ttest_ind(a,bb,equal_var=False))
    T=pd.concat([t.assign(coin=c) for c,ws in data["trades"].items() for t in ws.values()],ignore_index=True)
    T["days"]=T["duration_minutes"]/1440
    T["fb"]=pd.qcut(T["entry_forecast"].abs(),3,duplicates="drop")
    out["trades by |fc|: duration"]=T.groupby("fb",observed=True)["days"].agg(["mean","median"])
    return out
