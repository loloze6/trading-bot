def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float)
            d=pd.DataFrame(index=b.index)
            d["coin"]=coin; d["w"]=w
            d["r1"]=c/c.shift(1)-1
            d["r3"]=c/c.shift(3)-1
            d["r5"]=c/c.shift(5)-1
            d["r10"]=c/c.shift(10)-1
            d["r20"]=c/c.shift(20)-1
            d["rng"]=(h-l)/c.shift(1)
            d["cl"]=(c-l)/(h-l).replace(0,np.nan)
            d["vol20"]=d["r1"].rolling(20).std()
            d["rz"]=d["r1"]/d["vol20"].shift(1)
            d["vrel"]=b["volume"].astype(float)/b["volume"].astype(float).rolling(20).mean()
            d["dd20"]=c/c.rolling(20).max()-1
            d["dd60"]=c/c.rolling(60,min_periods=20).max()-1
            d["n1"]=c.shift(-1)/c-1
            d["n3"]=c.shift(-3)/c-1
            d["n5"]=c.shift(-5)/c-1
            d["pos"]=np.arange(len(b))
            ts=pd.to_datetime(b["timestamp"])
            d["wd"]=ts.dt.weekday.values
            d["yr"]=ts.dt.year.values
            d["day"]=ts.dt.floor("D").values
            d["fa"]=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")).values
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    drift1=D.groupby("coin")["n1"].mean()
    D["x1"]=D["n1"]-D["coin"].map(drift1)
    F=D[D.fa].copy()
    out={}
    out["counts"]=pd.Series({"fa_bars":len(F),"all":len(D),"coins":F.coin.nunique(),"days":F.day.nunique()})
    def tab(col,q=5,y="x1",df=F):
        g=pd.qcut(df[col],q,duplicates="drop")
        a=df.groupby(g,observed=True)[y].agg(["count","mean","std"])
        a["t"]=a["mean"]/(a["std"]/np.sqrt(a["count"]))
        a["lo"]=df.groupby(g,observed=True)[col].min().values
        a.index=[f"q{i+1}" for i in range(len(a))]
        return a.round(5)
    for col in ["r1","rz","r3","r5","r10","r20","rng","cl","vol20","vrel","dd20","dd60"]:
        out["n1x by "+col]=tab(col)
    G=F[F.pos%5==0].copy(); dr5=D[D.pos%5==0].groupby("coin")["n5"].mean(); G["x5"]=G["n5"]-G.coin.map(dr5)
    for col in ["r5","r10","r20","dd20","dd60","vol20"]:
        out["n5x by "+col]=tab(col,y="x5",df=G)
    H=F[F.pos%3==0].copy(); dr3=D[D.pos%3==0].groupby("coin")["n3"].mean(); H["x3"]=H["n3"]-H.coin.map(dr3)
    for col in ["r3","r10","dd20","dd60"]:
        out["n3x by "+col]=tab(col,y="x3",df=H)
    out["by weekday"]=F.groupby("wd")["x1"].agg(["count","mean","std"]).round(5)
    out["by year"]=F.groupby("yr")["x1"].agg(["count","mean"]).round(5)
    out["by coin"]=F.groupby("coin")["x1"].agg(["count","mean"]).round(5)
    out["by window"]=F.groupby("w")["x1"].agg(["count","mean"]).round(5)
    out["fa vs not n1"]=D.groupby("fa")["n1"].agg(["count","mean","std"]).round(5)
    return out
