def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
            d=pd.DataFrame({"coin":coin,"w":w})
            d["pos"]=np.arange(len(b))
            d["ts"]=pd.to_datetime(b["timestamp"])
            d["trend"]=b["regime_trend"]; d["agit"]=b["regime_agitation"]
            rng=(h-l).replace(0,np.nan)
            d["cl"]=(c-l)/rng
            d["r1"]=c/c.shift(1)-1
            d["r5"]=c/c.shift(5)-1
            d["r20"]=c/c.shift(20)-1
            d["r60"]=c/c.shift(60)-1
            lr=np.log(c).diff()
            d["vol20"]=lr.rolling(20).std()
            d["rngrel"]=(rng/c)/d["vol20"]
            d["body"]=(c-o)/rng
            d["volu"]=b["volume"]/b["volume"].rolling(20).mean()
            d["f1"]=c.shift(-1)/c-1
            d["f3"]=c.shift(-3)/c-1
            d["alloc"]=b["postRebalance_current_allocation"]
            d["wd"]=d["ts"].dt.weekday
            d["yr"]=d["ts"].dt.year
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    drift1=A.groupby("coin")["f1"].mean()
    A["x1"]=A["f1"]-A["coin"].map(drift1)
    A["s1"]=-A["x1"]  # short-direction excess
    F=A[(A.trend=="falling")&(A.agit=="calm")&A.s1.notna()].copy()
    out={}
    out["n_fc"]=len(F); out["mean_s1_all_fc"]=F.s1.mean()
    def tab(col,q=5):
        g=F.dropna(subset=[col]).copy()
        g["q"]=pd.qcut(g[col],q,labels=False,duplicates="drop")
        r=g.groupby("q").agg(n=("s1","size"),lo=(col,"min"),hi=(col,"max"),mean=("s1","mean"),sd=("s1","std"))
        r["t"]=r["mean"]/(r["sd"]/np.sqrt(r["n"]))
        return r.drop(columns="sd")
    for col in ["cl","r1","r5","r20","r60","vol20","rngrel","body","volu"]:
        out["q_"+col]=tab(col)
    r=F.groupby("wd").agg(n=("s1","size"),mean=("s1","mean"),sd=("s1","std")); r["t"]=r["mean"]/(r["sd"]/np.sqrt(r["n"])); out["wd"]=r.drop(columns="sd")
    r=F.groupby("w").agg(n=("s1","size"),mean=("s1","mean")); out["by_window"]=r
    r=F.groupby("coin").agg(n=("s1","size"),mean=("s1","mean")); out["by_coin"]=r
    # 3-day non-overlapping
    G=A[(A.trend=="falling")&(A.agit=="calm")&(A.pos%3==0)&A.f3.notna()].copy()
    d3=A[A.pos%3==0].groupby("coin")["f3"].mean()
    G["s3"]=-(G.f3-G.coin.map(d3))
    for col in ["cl","r5","r20","rngrel"]:
        g=G.dropna(subset=[col]).copy(); g["q"]=pd.qcut(g[col],5,labels=False,duplicates="drop")
        r=g.groupby("q").agg(n=("s3","size"),mean=("s3","mean"),sd=("s3","std")); r["t"]=r["mean"]/(r["sd"]/np.sqrt(r["n"]))
        out["h3_"+col]=r.drop(columns="sd")
    return out
