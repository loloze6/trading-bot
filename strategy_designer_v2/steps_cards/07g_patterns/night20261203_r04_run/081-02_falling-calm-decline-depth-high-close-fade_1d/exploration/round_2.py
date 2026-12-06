def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
            d=pd.DataFrame(index=b.index)
            d["coin"]=coin; d["w"]=w
            d["pos"]=np.arange(len(b))
            d["ts"]=pd.to_datetime(b["timestamp"])
            d["trend"]=b["regime_trend"].values; d["agit"]=b["regime_agitation"].values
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
            d["dist20hi"]=c/h.rolling(20).max()-1
            d["f1"]=c.shift(-1)/c-1
            d["f3"]=c.shift(-3)/c-1
            d["wd"]=d["ts"].dt.weekday
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    drift1=A.groupby("coin")["f1"].mean()
    A["s1"]=-(A["f1"]-A["coin"].map(drift1))
    F=A[(A.trend=="falling")&(A.agit=="calm")&A.s1.notna()].copy()
    out={}
    out["n_fc"]=len(F); out["mean_s1_all_fc"]=float(F.s1.mean())
    out["t_s1_all_fc"]=float(F.s1.mean()/(F.s1.std()/np.sqrt(len(F))))
    def tab(G,col,y,q=5):
        g=G.dropna(subset=[col,y]).copy()
        g["q"]=pd.qcut(g[col],q,labels=False,duplicates="drop")
        r=g.groupby("q").agg(n=(y,"size"),lo=(col,"min"),hi=(col,"max"),mean=(y,"mean"),sd=(y,"std"))
        r["t"]=r["mean"]/(r["sd"]/np.sqrt(r["n"]))
        return r.drop(columns="sd").round(4)
    for col in ["cl","r1","r5","r20","r60","vol20","rngrel","body","volu","dist20hi"]:
        out["q_"+col]=tab(F,col,"s1")
    r=F.groupby("wd").agg(n=("s1","size"),mean=("s1","mean"),sd=("s1","std")); r["t"]=r["mean"]/(r["sd"]/np.sqrt(r["n"])); out["wd"]=r.drop(columns="sd").round(4)
    r=F.groupby("w").agg(n=("s1","size"),mean=("s1","mean")); out["by_window"]=r.round(4)
    r=F.groupby("coin").agg(n=("s1","size"),mean=("s1","mean")); out["by_coin"]=r.round(4)
    G=A[(A.trend=="falling")&(A.agit=="calm")&(A.pos%3==0)&A.f3.notna()].copy()
    d3=A[A.pos%3==0].groupby("coin")["f3"].mean()
    G["s3"]=-(G.f3-G.coin.map(d3))
    for col in ["cl","r1","r5","r20","dist20hi","rngrel"]:
        out["h3_"+col]=tab(G,col,"s3")
    return out
