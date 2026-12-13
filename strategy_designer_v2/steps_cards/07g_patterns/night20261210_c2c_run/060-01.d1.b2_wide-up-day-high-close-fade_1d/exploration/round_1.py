def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]; v=b["volume"]
            r1=c.pct_change()
            df=pd.DataFrame({"coin":coin,"win":w,"ts":pd.to_datetime(b["timestamp"]),
                "fa":(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated"),
                "trend":b["regime_trend"],"agit":b["regime_agitation"],
                "cloc":(c-l)/(h-l).replace(0,np.nan),
                "r1":r1,"r3":c/c.shift(3)-1,"r10":c/c.shift(10)-1,"r20":c/c.shift(20)-1,
                "rng":((h-l)/c)/r1.rolling(20).std(),
                "body":(c-o)/(h-l).replace(0,np.nan),
                "vol":v/v.rolling(20).mean(),
                "dhi":c/h.rolling(20).max()-1,"dlo":c/l.rolling(20).min()-1,
                "f1":c.shift(-1)/c-1,"f3":c.shift(-3)/c-1,"f5":c.shift(-5)/c-1,
                "pos":np.arange(len(b)),
                "alloc":b["postRebalance_current_allocation"]})
            rows.append(df)
    d=pd.concat(rows,ignore_index=True)
    out={}
    # drift per coin over all windows
    for h in [1,3,5]:
        g=d[d.pos%h==0]
        drift=g.groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"]=d[f"f{h}"]-d.coin.map(drift)
    fa=d[d.fa]
    out["regime counts"]=d.groupby(["trend","agit"]).size()
    out["fa coin-days by coin"]=fa.groupby("coin").size()
    def tab(feat,h):
        g=fa[(fa.pos%h==0)].dropna(subset=[feat,f"x{h}"]).copy()
        g["q"]=pd.qcut(g[feat],5,labels=False,duplicates="drop")
        t=g.groupby("q")[f"x{h}"].agg(["count","mean","std"])
        t["t"]=t["mean"]/(t["std"]/np.sqrt(t["count"]))
        t["featmean"]=g.groupby("q")[feat].mean()
        rho,p=stats.spearmanr(g[feat],g[f"x{h}"])
        t.loc["rho"]=[len(g),rho,p,np.nan,np.nan]
        return t.round(4)
    for feat in ["cloc","r1","r3","r10","r20","rng","body","vol","dhi","dlo"]:
        for h in [1,5]:
            out[f"{feat} h{h}"]=tab(feat,h)
    g=fa.dropna(subset=["x1"])
    wd=g.groupby(g.ts.dt.dayofweek)["x1"].agg(["count","mean","std"]); wd["t"]=wd["mean"]/(wd["std"]/np.sqrt(wd["count"]))
    out["weekday h1"]=wd.round(4)
    yr=g.groupby(g.ts.dt.year)["x1"].agg(["count","mean"]); out["year h1"]=yr.round(4)
    return out
