def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]; daily=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; rng=(b["high"]-b["low"])
            ratio=rng/rng.rolling(84,min_periods=21).mean()
            b["ratio"]=ratio
            b["fwd6"]=c.shift(-6)/c-1
            b["fwd1"]=c.shift(-1)/c-1
            b["up"]=(c>b["open"]).astype(int)
            b["clv"]=((c-b["low"])/rng.replace(0,np.nan))
            b["ret6p"]=c/c.shift(6)-1
            b["tr60"]=c/c.shift(360)-1
            b["vol30"]=np.log(c).diff().rolling(180).std()
            b["volrel"]=b["vol30"]/np.log(c).diff().rolling(180,min_periods=60).std().rolling(360,min_periods=60).median()
            b["inprof"]=(b["regime"]=="unknown").astype(int)
            b["alloc"]=b["postRebalance_current_allocation"]
            b["coin"]=coin; b["w"]=w; b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            b["pos"]=np.arange(len(b))
            rows.append(b)
    A=pd.concat(rows)
    g=A[A.pos%6==0].dropna(subset=["fwd6"]).copy()
    drift=g.groupby("coin")["fwd6"].mean()
    g["ex"]=g["fwd6"]-g["coin"].map(drift)
    gp=g[g.inprof==1].copy()
    gn=g[g.inprof==0]
    out={}
    def summ(df,key):
        r=df.groupby(key)["ex"].agg(["count","mean","std"])
        r["t"]=r["mean"]/(r["std"]/np.sqrt(r["count"]))
        r["tot"]=df.groupby(key)["fwd6"].mean()
        return r
    gp["rq"]=pd.qcut(gp["ratio"],5,labels=False)
    gn2=gn.dropna(subset=["ratio"]).copy(); gn2["rq"]=pd.qcut(gn2["ratio"],5,labels=False)
    out["inprof by ratio quintile"]=summ(gp,"rq")
    out["outprof by ratio quintile"]=summ(gn2,"rq")
    out["inprof top quintile by up close"]=summ(gp[gp.rq==4],"up")
    out["inprof all by up close"]=summ(gp,"up")
    gp["clvq"]=pd.qcut(gp["clv"],3,labels=False,duplicates="drop")
    out["inprof top quintile by close location tercile"]=summ(gp[gp.rq==4],"clvq")
    gp["volq"]=pd.qcut(gp["volrel"],2,labels=False)
    out["inprof by vol half x top"]=gp.assign(top=(gp.rq==4).astype(int)).groupby(["volq","top"])["ex"].agg(["count","mean"])
    gp["tq"]=pd.qcut(gp["tr60"],3,labels=False)
    out["inprof by trend tercile x top"]=gp.assign(top=(gp.rq==4).astype(int)).groupby(["tq","top"])["ex"].agg(["count","mean"])
    out["inprof by year x top"]=gp.assign(top=(gp.rq==4).astype(int)).groupby(["year","top"])["ex"].mean().unstack()
    # book: allocation and turnover
    out["alloc by ratio quintile"]=gp.groupby("rq")["alloc"].mean()
    A["turn"]=(A["alloc"]-A["previous_allocation"]).abs()
    out["mean turnover per bar in prof, mean alloc"]=pd.Series({"turn":A.loc[A.inprof==1,"turn"].mean(),"alloc":A.loc[A.inprof==1,"alloc"].mean(),"share_inprof":A.inprof.mean()})
    # holding horizon 12 / 18 bars for top quintile
    for h in [12,24]:
        A["f"]=A.groupby(["coin","w"])["close"].transform(lambda s: s.shift(-h)/s-1)
        gg=A[(A.pos%h==0)].dropna(subset=["f","ratio"]).copy()
        d=gg.groupby("coin")["f"].mean(); gg["ex"]=gg["f"]-gg["coin"].map(d)
        gg=gg[gg.inprof==1]; gg["rq"]=pd.qcut(gg["ratio"],5,labels=False)
        out[f"inprof ratio quintile h{h}"]=summ(gg.assign(fwd6=gg["f"]),"rq")
    return out
