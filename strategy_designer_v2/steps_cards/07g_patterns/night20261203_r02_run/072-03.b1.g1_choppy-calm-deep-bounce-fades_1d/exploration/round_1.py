def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r1=c.pct_change()
            hh=b["high"].rolling(20).max(); ll=b["low"].rolling(20).min()
            sd=r1.rolling(20).std()
            b["depth"]=(c-hh)/hh/sd
            b["r1"]=r1; b["r5"]=c/c.shift(5)-1; b["r20"]=c/c.shift(20)-1
            b["volr"]=sd/r1.rolling(60).std()
            b["rpos"]=(c-ll)/(hh-ll)
            b["clv"]=(c-b["low"])/(b["high"]-b["low"])
            for h in (1,3,10):
                b[f"f{h}"]=c.shift(-h)/c-1
            b["pos"]=np.arange(len(b)); b["coin"]=coin; b["w"]=w
            b["cc"]=(b.regime_trend=="choppy")&(b.regime_agitation=="calm")
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            rows.append(b)
    a=pd.concat(rows)
    out={}
    for h in (10,3,1):
        col=f"f{h}"
        g=a[a.pos%h==0]
        drift=g.groupby("coin")[col].mean()
        x=g[g.cc].dropna(subset=[col,"depth"]).copy()
        x["ex"]=-(x[col]-x.coin.map(drift))
        out[f"h{h} cc short ex mean/n/t"]=f"{x.ex.mean():.4f} n {len(x)} t {x.ex.mean()/x.ex.std()*np.sqrt(len(x)):.2f}"
        for f in ["depth","r1","r5","r20","volr","rpos","clv"]:
            rr=stats.spearmanr(x[f],x["ex"],nan_policy="omit")
            out[f"h{h} rho {f}"]=f"{rr.correlation:.3f} p {rr.pvalue:.3f}"
        if h==10:
            for f in ["depth","r20","r5","volr","rpos"]:
                q=pd.qcut(x[f],5,labels=False,duplicates="drop")
                m=x.groupby(q)["ex"].agg(["mean","count","std"])
                m["t"]=m["mean"]/m["std"]*np.sqrt(m["count"])
                out[f"h10 q {f}"]=m[["mean","count","t"]]
            out["h10 by window"]=x.groupby("w")["ex"].agg(["mean","count"])
            out["h10 by coin"]=x.groupby("coin")["ex"].agg(["mean","count"])
        if h==1:
            out["h1 weekday"]=x.groupby("wd")["ex"].agg(["mean","count"])
            x["up"]=x.r1>0
            q=pd.qcut(x["depth"],3,labels=False,duplicates="drop")
            out["h1 depth tercile x up"]=x.groupby([q,"up"])["ex"].agg(["mean","count"])
    return out
