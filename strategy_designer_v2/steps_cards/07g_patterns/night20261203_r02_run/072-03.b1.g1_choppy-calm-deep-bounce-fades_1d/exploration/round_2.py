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
            b["r1"]=r1
            b["rpos"]=(c-ll)/(hh-ll)
            b["clv"]=(c-b["low"])/(b["high"]-b["low"])
            b["rng"]=(b["high"]-b["low"])/c/sd
            for h in (1,2,3,5,10):
                b[f"f{h}"]=c.shift(-h)/c-1
            b["pos"]=np.arange(len(b)); b["coin"]=coin; b["w"]=w
            b["wn"]=int(w[1:])
            b["cc"]=(b.regime_trend=="choppy")&(b.regime_agitation=="calm")
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    a=pd.concat(rows)
    out={}
    # clv at h1: quintiles, by window half, by coin, day-clustered t
    g=a.copy()
    drift=g.groupby("coin")["f1"].mean()
    x=g[g.cc].dropna(subset=["f1","clv"]).copy()
    x["ex"]=-(x.f1-x.coin.map(drift))
    q=pd.qcut(x.clv,5,labels=False)
    m=x.groupby(q)["ex"].agg(["mean","count","std"]); m["t"]=m["mean"]/m["std"]*np.sqrt(m["count"])
    out["h1 clv quintiles"]=m
    x["clvc"]=x.clv-0.5
    d=x.groupby("day").apply(lambda z: pd.Series({"s":(z.clvc*z.ex).sum()}))
    sl,ic,rv,pv,se=stats.linregress(x.clvc,x.ex)
    # day clustered se
    res=x.ex-(ic+sl*x.clvc)
    xc=x.clvc-x.clvc.mean()
    num=(xc*res).groupby(x.day).sum()
    se_cl=np.sqrt((num**2).sum())/(xc**2).sum()
    out["h1 clv slope / t cl / days"]=f"{sl:.4f} t {sl/se_cl:.2f} days {x.day.nunique()}"
    x["early"]=x.wn<=12
    for e,z in x.groupby("early"):
        rr=stats.spearmanr(z.clv,z.ex)
        out[f"h1 clv rho early={e}"]=f"{rr.correlation:.3f} p {rr.pvalue:.3f} n {len(z)}"
    out["h1 clv rho by coin"]=x.groupby("coin").apply(lambda z: pd.Series({"rho":stats.spearmanr(z.clv,z.ex).correlation,"n":len(z)}))
    # clv not in cc (control)
    y=g[~g.cc & (g.regime_trend!="unknown")].dropna(subset=["f1","clv"]).copy()
    y["ex"]=-(y.f1-y.coin.map(drift))
    rr=stats.spearmanr(y.clv,y.ex); out["h1 clv rho outside cc"]=f"{rr.correlation:.3f} p {rr.pvalue:.3f} n {len(y)}"
    # clv over h2,h3 in cc
    for h in (2,3,5):
        gg=a[a.pos%h==0]; dr=gg.groupby("coin")[f"f{h}"].mean()
        z=gg[gg.cc].dropna(subset=[f"f{h}","clv"]).copy(); z["ex"]=-(z[f"f{h}"]-z.coin.map(dr))
        rr=stats.spearmanr(z.clv,z.ex); out[f"h{h} clv rho"]=f"{rr.correlation:.3f} p {rr.pvalue:.3f} n {len(z)}"
    # depth at h10, all 10 grid offsets
    res=[]
    for off in range(10):
        gg=a[(a.pos%10)==off]; dr=a[a.pos%10==0].groupby("coin")["f10"].mean()
        z=gg[gg.cc].dropna(subset=["f10","depth"]).copy(); z["ex"]=-(z.f10-z.coin.map(dr))
        rr=stats.spearmanr(z.depth,z.ex)
        res.append({"off":off,"rho":rr.correlation,"p":rr.pvalue,"n":len(z),"mean":z.ex.mean()})
    out["h10 depth rho by grid offset"]=pd.DataFrame(res)
    res=[]
    for h in (3,5):
        for off in range(h):
            gg=a[(a.pos%h)==off]; dr=a[a.pos%h==0].groupby("coin")[f"f{h}"].mean()
            z=gg[gg.cc].dropna(subset=[f"f{h}","depth"]).copy(); z["ex"]=-(z[f"f{h}"]-z.coin.map(dr))
            rr=stats.spearmanr(z.depth,z.ex)
            res.append({"h":h,"off":off,"rho":rr.correlation,"n":len(z)})
    out["h3,h5 depth rho by offset"]=pd.DataFrame(res)
    # depth early/late windows on all cc bars h10 (overlapping, info only)
    dr=a[a.pos%10==0].groupby("coin")["f10"].mean()
    z=a[a.cc].dropna(subset=["f10","depth"]).copy(); z["ex"]=-(z.f10-z.coin.map(dr)); z["early"]=z.wn<=12
    out["h10 depth rho early/late (overlap)"]=z.groupby("early").apply(lambda u: pd.Series({"rho":stats.spearmanr(u.depth,u.ex).correlation,"n":len(u)}))
    out["h10 depth rho by coin (overlap)"]=z.groupby("coin").apply(lambda u: pd.Series({"rho":stats.spearmanr(u.depth,u.ex).correlation,"n":len(u)}))
    return out
