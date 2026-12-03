def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float); o=b["open"].astype(float)
            rng=(h-l).replace(0,np.nan)
            b["clv"]=(c-l)/rng  # 0 low, 1 high
            b["r1"]=c.pct_change()
            b["r3"]=c/c.shift(3)-1
            b["r5"]=c/c.shift(5)-1
            b["r10"]=c/c.shift(10)-1
            b["r20"]=c/c.shift(20)-1
            lr=np.log(c).diff()
            b["vol20"]=lr.rolling(20).std()
            b["rngw"]=(h-l)/c
            b["rngrel"]=b["rngw"]/b["rngw"].rolling(20).mean()
            b["body"]=(c-o)/rng
            b["f1"]=c.shift(-1)/c-1
            b["f3"]=c.shift(-3)/c-1
            b["f5"]=c.shift(-5)/c-1
            b["pos"]=np.arange(len(b))
            b["coin"]=coin; b["w"]=w
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.dayofweek
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["ca"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    # coin mean daily return over all windows
    mu1=d.groupby("coin")["r1"].mean()
    d["mu1"]=d["coin"].map(mu1)
    d["x1"]=d["f1"]-d["mu1"]; d["x3"]=d["f3"]-3*d["mu1"]; d["x5"]=d["f5"]-5*d["mu1"]
    ca=d[d["ca"]].copy()
    out={}
    out["n_ca_bars"]=len(ca); out["n_ca_by_coin"]=ca.groupby("coin").size()
    def tab(df,col,tgt="x1",q=5):
        g=pd.qcut(df[col],q,duplicates="drop")
        t=df.groupby(g,observed=True)[tgt].agg(["mean","count","std"])
        t["t"]=t["mean"]/(t["std"]/np.sqrt(t["count"]))
        return t[["mean","count","t"]]
    for col in ["clv","r1","r3","r5","r10","r20","rngrel","vol20","body"]:
        out["ca_x1_by_"+col]=tab(ca,col)
    # 3-day non-overlapping
    ca3=ca[ca["pos"]%3==0]
    for col in ["clv","r3","r5","r10","r20"]:
        out["ca_x3_by_"+col]=tab(ca3,col,"x3")
    out["ca_x1_by_wd"]=ca.groupby("wd")["x1"].agg(["mean","count"])
    out["ca_x1_by_yr"]=ca.groupby("yr")["x1"].agg(["mean","count"])
    out["ca_x1_by_coin"]=ca.groupby("coin")["x1"].agg(["mean","count"])
    # other regimes clv comparison
    d["reg"]=d["regime_trend"]+"_"+d["regime_agitation"]
    d["clvq"]=pd.qcut(d["clv"],5,labels=False,duplicates="drop")
    out["all_x1_by_reg_clvq"]=d.groupby(["reg","clvq"])["x1"].mean().unstack()
    return out
