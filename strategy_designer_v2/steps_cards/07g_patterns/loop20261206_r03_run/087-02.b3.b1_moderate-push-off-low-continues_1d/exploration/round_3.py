def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    recs=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];r=c.pct_change();sd=r.rolling(30).std()
            b["push"]=(c-c.rolling(3).min())/c.rolling(3).min()/sd
            b["push5"]=(c-c.rolling(5).min())/c.rolling(5).min()/sd
            b["dhi20"]=(c/c.rolling(20).max()-1)/sd
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["coin"]=coin;b["win"]=w;b["pos"]=np.arange(len(b))
            for H in [3,5]:
                b["f%d"%H]=c.shift(-H)/c-1
            recs.append(b)
    d=pd.concat(recs,ignore_index=True)
    for H in [3,5]:
        g=d[d.pos%H==0]
        m=g.groupby("coin")["f%d"%H].mean()
        d["ex%d"%H]=d["f%d"%H]-d["coin"].map(m)
    ra=d[(d.regime_trend=="rising")&(d.regime_agitation=="agitated")]
    out={}
    def clus_slope(x,f,y):
        X=x[f]-x[f].mean();b=(X*x[y]).sum()/(X**2).sum()
        e=x[y]-x[y].mean()-b*X
        s=(X*e).groupby(x["day"]).sum()
        se=np.sqrt((s**2).sum())/(X**2).sum()
        return b,b/se,x["day"].nunique(),len(x)
    for f in ["push","push5"]:
        for H in [3,5]:
            x=ra[ra.pos%H==0][[f,"ex%d"%H,"day","coin","yr"]].dropna()
            out[f"slope_{f}_H{H}"]=pd.Series(clus_slope(x,f,"ex%d"%H),index=["slope","t_day","days","n"])
            x["hi"]=x[f]>x[f].median()
            out[f"{f}_H{H}_yr"]=x.groupby(["yr","hi"])["ex%d"%H].mean().unstack()
            out[f"{f}_H{H}_coin"]=x.groupby(["coin","hi"])["ex%d"%H].mean().unstack()
            out[f"{f}_H{H}_win_half"]=x.assign(h=x.index%2).groupby("hi")["ex%d"%H].agg(["mean","count"])
    # other regimes for push5 H5 slope
    for (tr,ag),gg in d.groupby(["regime_trend","regime_agitation"]):
        x=gg[gg.pos%5==0][["push5","ex5","day"]].dropna()
        if len(x)>50: out[f"push5_H5_{tr}_{ag}"]=pd.Series(clus_slope(x,"push5","ex5"),index=["slope","t_day","days","n"])
    return out
