def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r=c.pct_change()
            b["r1"]=r
            b["vol20"]=r.rolling(20).std()
            b["scaled20"]=(c/c.shift(20)-1)/b["vol20"]
            hi=b["high"].rolling(20).max(); lo=b["low"].rolling(20).min()
            b["rangepos"]=(c-lo)/(hi-lo)
            b["clv"]=(c-b["low"])/(b["high"]-b["low"])
            b["range1"]=(b["high"]-b["low"])/c/b["vol20"]
            b["f5"]=c.shift(-5)/c-1
            b["f1"]=c.shift(-1)/c-1
            b["pos"]=b["postRebalance_current_allocation"]
            b["gain"]=b["pos"]*b["f1"]
            b["i"]=np.arange(len(b)); b["coin"]=coin; b["w"]=w
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    grid_all=d[(d.i%5==0)&d.f5.notna()]
    drift=grid_all.groupby("coin").f5.mean()
    d["ex5"]=d.f5-d.coin.map(drift)
    cc=d[(d.regime_trend=="choppy")&(d.regime_agitation=="calm")].copy()
    out={}
    # all five grid offsets to enlarge evidence (report each offset separately for robustness)
    def slope_by_offset(col):
        res=[]
        for o in range(5):
            g=cc[(cc.i%5==o)].dropna(subset=[col,"ex5"])
            if len(g)<10: continue
            s=stats.linregress(g[col],g.ex5)
            res.append({"offset":o,"n":len(g),"slope":s.slope,"t":s.slope/s.stderr})
        return pd.DataFrame(res)
    for col in ["clv","rangepos","scaled20","r1","range1"]:
        out["slope ex5 on "+col+" by grid offset"]=slope_by_offset(col)
    # clv terciles on all cc days, by year (overlapping, info only)
    x=cc.dropna(subset=["clv","ex5"]).copy()
    x["t3"]=pd.qcut(x.clv,3,labels=False)
    out["clv tercile ex5 by year (all days)"]=x.pivot_table(index="yr",columns="t3",values="ex5",aggfunc="mean")
    out["clv tercile ex5 by coin (all days)"]=x.pivot_table(index="coin",columns="t3",values="ex5",aggfunc="mean")
    x["r3"]=pd.qcut(x.rangepos,3,labels=False)
    out["rangepos tercile ex5 by coin (all days)"]=x.pivot_table(index="coin",columns="r3",values="ex5",aggfunc="mean")
    # long vs short book gain in cc
    out["gain by side in cc"]=cc.assign(side=np.sign(cc.pos)).groupby("side").gain.agg(["size","mean"])
    # biggest gains/losses: forecast and clv before
    gg=cc.dropna(subset=["gain"])
    top=gg.nlargest(20,"gain"); bot=gg.nsmallest(20,"gain")
    out["top20 gains: mean pos, clv, scaled20, r1"]=top[["pos","clv","scaled20","r1","f1"]].mean()
    out["worst20: mean pos, clv, scaled20, r1"]=bot[["pos","clv","scaled20","r1","f1"]].mean()
    return out
