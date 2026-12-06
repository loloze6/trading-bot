def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float)
            rng=(h-l).replace(0,np.nan)
            b["clv"]=(c-l)/rng
            b["r1"]=c.pct_change()
            lr=np.log(c).diff()
            b["vol60"]=lr.rolling(60,min_periods=20).std().shift(1)
            b["z1"]=lr/b["vol60"]
            b["f1"]=c.shift(-1)/c-1
            b["f2"]=c.shift(-2)/c-1
            b["pos"]=np.arange(len(b))
            b["coin"]=coin; b["w"]=w
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            b["ca"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    mu=d.groupby("coin")["r1"].mean(); d["mu1"]=d["coin"].map(mu)
    d["x1"]=d["f1"]-d["mu1"]; d["x2"]=d["f2"]-2*d["mu1"]
    d["reg"]=d["regime_trend"]+"_"+d["regime_agitation"]
    def dayt(df,col):
        df=df.dropna(subset=[col])
        s=df.groupby("day")[col].sum(); n=df.groupby("day")[col].size()
        m=s.sum()/n.sum(); dev=(df[col]-m).groupby(df["day"]).sum()
        D=len(dev); se=np.sqrt((dev**2).sum()*D/(D-1))/n.sum()
        return pd.Series({"mean":m,"t_day":m/se,"cases":n.sum(),"days":D})
    ca=d[d["ca"]].copy()
    out={}
    ca["zq"]=pd.qcut(ca["z1"],5,labels=False)
    out["ca_x1_by_z1q"]=ca.groupby("zq").apply(lambda g:dayt(g,"x1"))
    out["ca_z1_range"]=ca.groupby("zq")["z1"].agg(["min","max"])
    ca2=ca[ca["pos"]%2==0]
    out["ca_x2_by_z1q"]=ca2.groupby("zq").apply(lambda g:dayt(g,"x2"))
    # drop vs clv 2x2
    ca["drop"]=ca["z1"]<ca["z1"].quantile(0.2)
    ca["lowc"]=ca["clv"]<0.25
    out["ca_drop_x_lowclv"]=ca.groupby(["drop","lowc"]).apply(lambda g:dayt(g,"x1"))
    # within falls only: grading
    fl=ca[ca["z1"]<0].copy()
    fl["q"]=pd.qcut(fl["z1"],3,labels=False)
    out["ca_falls_terciles"]=fl.groupby("q").apply(lambda g:dayt(g,"x1"))
    out["ca_drop_by_coin"]=ca[ca["drop"]].groupby("coin")["x1"].agg(["mean","count"])
    out["ca_drop_by_yr"]=ca[ca["drop"]].groupby("yr")["x1"].agg(["mean","count"])
    out["ca_drop_by_w"]=ca[ca["drop"]].groupby("w")["x1"].agg(["mean","count"])
    # other regimes, bottom z quintile overall thresholds
    thr=d["z1"].quantile(0.2)
    out["allreg_drop_x1"]=d[d["z1"]<thr].groupby("reg").apply(lambda g:dayt(g,"x1"))
    corr=ca[["z1","clv","x1"]].corr(method="spearman")
    out["spearman"]=corr
    return out
