def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float)
            r=c.pct_change()
            sd=r.rolling(20).std()
            rng=(h-l)/c.shift(1)/sd
            loc=(c-l)/(h-l)
            pos=np.arange(len(b))
            for H in (1,2,3,5):
                b[f"f{H}"]=c.shift(-H)/c-1
            b["rng"]=rng; b["loc"]=loc; b["coin"]=coin; b["w"]=w; b["pos"]=pos
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            b["r1"]=r
            rows.append(b[["coin","w","yr","pos","regime_trend","regime_agitation","rng","loc","r1","forecast","f1","f2","f3","f5"]])
    d=pd.concat(rows,ignore_index=True)
    out={}
    # drifts per coin over all windows, per horizon, non-overlapping
    drift={}
    for H in (1,2,3,5):
        g=d[d["pos"]%H==0]
        drift[H]=g.groupby("coin")[f"f{H}"].mean()
    for H in (1,2,3,5):
        d[f"x{H}"]=d[f"f{H}"]-d["coin"].map(drift[H])
    fa=(d.regime_trend=="falling")&(d.regime_agitation=="agitated")
    d["fa"]=fa
    d["locb"]=pd.cut(d["loc"],[-0.01,0.25,0.5,0.75,1.01],labels=["q1low","q2","q3","q4high"])
    d["wide"]=d["rng"]>=2
    def summ(g,H):
        x=g[f"x{H}"].dropna()
        n=len(x)
        return pd.Series({"n":n,"mean%":x.mean()*100,"t":x.mean()/(x.std()/np.sqrt(n)) if n>2 else np.nan})
    for H in (1,2,3,5):
        s=d[d["pos"]%H==0]
        out[f"FA loc x wide, excess long-dir, H{H}"]=s[s.fa].groupby(["wide","locb"]).apply(lambda g:summ(g,H)).round(3)
    s=d
    out["all regimes loc, H1 (wide)"]=s[s.wide].groupby([s.regime_trend+"_"+s.regime_agitation,"locb"]).apply(lambda g:summ(g,1)).unstack("locb").round(2) if False else s[s.wide].groupby([s.regime_trend+"_"+s.regime_agitation,"locb"]).apply(lambda g:summ(g,1)).round(3)
    c=d[fa&(d.forecast<0)]
    out["cases by coin H1"]=c.groupby("coin").apply(lambda g:summ(g,1)).round(3)
    out["cases by year H1"]=c.groupby("yr").apply(lambda g:summ(g,1)).round(3)
    out["cases by day-return sign H1"]=c.groupby(c.r1>0).apply(lambda g:summ(g,1)).round(3)
    a=d[fa&d["loc"].notna()&d.f1.notna()]
    out["FA all days corr loc vs f1 (spearman)"]=str(stats.spearmanr(a["loc"],a["f1"]))
    out["FA r1 quintile H1"]=a.groupby(pd.qcut(a.r1,5)).apply(lambda g:summ(g,1)).round(3)
    return out
