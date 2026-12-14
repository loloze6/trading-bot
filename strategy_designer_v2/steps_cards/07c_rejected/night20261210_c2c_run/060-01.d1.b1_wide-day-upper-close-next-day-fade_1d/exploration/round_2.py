def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float); o=b["open"].astype(float)
            r=c.pct_change()
            sd=r.rolling(20).std()
            b["rng"]=(h-l)/c.shift(1)/sd
            b["loc"]=(c-l)/(h-l)
            b["r1"]=r; b["rz"]=r/sd
            b["r5p"]=c/c.shift(5)-1
            b["r20p"]=c/c.shift(20)-1
            b["upwick"]=(h-np.maximum(o,c))/(h-l)
            for H in (1,2,3,5):
                b[f"f{H}"]=c.shift(-H)/c-1
            b["coin"]=coin; b["w"]=w; b["pos"]=np.arange(len(b))
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    drift={}
    for H in (1,2,3,5):
        g=d[d["pos"]%H==0]; drift[H]=g.groupby("coin")[f"f{H}"].mean()
        d[f"s{H}"]=-(d[f"f{H}"]-d["coin"].map(drift[H]))  # short-direction excess
    fa=(d.regime_trend=="falling")&(d.regime_agitation=="agitated")
    a=d[fa].copy()
    def summ(g,H):
        x=g[f"s{H}"].dropna(); n=len(x)
        return pd.Series({"n":n,"short%":x.mean()*100,"t":x.mean()/(x.std()/np.sqrt(n)) if n>2 else np.nan})
    out={}
    hi=a[a["loc"]>=0.5]
    for H in (1,2,3,5):
        s=hi[hi.pos%H==0]
        out[f"FA upper-half close by 5d return quintile, short H{H}"]=s.groupby(pd.qcut(s.r5p,4)).apply(lambda g:summ(g,H)).round(3)
    s=hi
    out["FA upper close by 20d return quartile H1"]=s.groupby(pd.qcut(s.r20p,4)).apply(lambda g:summ(g,1)).round(3)
    out["FA upper close by day return z quartile H1"]=s.groupby(pd.qcut(s.rz,4)).apply(lambda g:summ(g,1)).round(3)
    out["FA upper close by upper wick tercile H1"]=s.groupby(pd.qcut(s.upwick,3,duplicates="drop")).apply(lambda g:summ(g,1)).round(3)
    out["FA upper close by loc decile-ish H1"]=s.groupby(pd.cut(s["loc"],[0.5,0.7,0.85,0.95,1.01])).apply(lambda g:summ(g,1)).round(3)
    out["FA upper close by coin H1"]=s.groupby("coin").apply(lambda g:summ(g,1)).round(3)
    out["FA all days by 5d return quartile, short H1"]=a.groupby(pd.qcut(a.r5p,4)).apply(lambda g:summ(g,1)).round(3)
    s3=a[a.pos%3==0]
    out["FA all days by 5d return quartile, short H3"]=s3.groupby(pd.qcut(s3.r5p,4)).apply(lambda g:summ(g,3)).round(3)
    out["FA up day (r1>0) by loc half, short H1"]=a[a.r1>0].groupby(a["loc"]>=0.5).apply(lambda g:summ(g,1)).round(3)
    return out
