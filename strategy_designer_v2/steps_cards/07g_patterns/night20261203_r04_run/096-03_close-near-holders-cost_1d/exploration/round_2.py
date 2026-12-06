def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out={}
    # drift per coin per horizon
    def drift_for(H):
        allg=[]
        for coin,ws in data["bars"].items():
            for w,b in ws.items():
                c=b["close"].reset_index(drop=True)
                f=(c.shift(-H)/c-1).iloc[::H].dropna()
                allg.append(pd.DataFrame({"coin":coin,"f":f}))
        return pd.concat(allg).groupby("coin")["f"].mean()
    def build(H,offset=0):
        dr=drift_for(H); rows=[]
        for coin,ws in data["bars"].items():
            for w,b in ws.items():
                b=b.reset_index(drop=True).copy(); c=b["close"]
                b["fwd"]=c.shift(-H)/c-1
                r=c/c.shift(1)-1
                b["r1"]=r
                b["sd20"]=r.rolling(20).std()
                b["z1"]=r/b["sd20"]
                b["r3"]=c/c.shift(3)-1
                b["z3"]=b["r3"]/(b["sd20"]*np.sqrt(3))
                b["clv"]=(c-b["low"])/(b["high"]-b["low"])
                b["fc"]=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")
                b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
                b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
                g=b.iloc[offset::H]
                g=g[g["fc"]&g["fwd"].notna()].copy(); g["coin"]=coin; g["w"]=w
                g["ex"]=-(g["fwd"]-dr[coin]); rows.append(g)
        return pd.concat(rows)
    def clus_slope(d,x):
        d=d.dropna(subset=[x,"ex"]).copy()
        X=d[x].values; Y=d["ex"].values
        xm=X.mean(); b=((X-xm)*(Y-Y.mean())).sum()/((X-xm)**2).sum()
        a=Y.mean()-b*xm; e=Y-a-b*X
        s=pd.Series((X-xm)*e).groupby(d["day"].values).sum()
        se=np.sqrt((s**2).sum())/((X-xm)**2).sum()
        return b, b/se, len(d), d["day"].nunique()
    res={}
    for H in [1,3,5,10]:
        d=build(H)
        for x in ["r1","z1","r3","z3","clv"]:
            b,t,n,nd=clus_slope(d,x); res[(H,x)]=(b,t,n,nd)
    out["slopes_ex_short_on_x (neg slope=larger fall after lower x)"]=pd.DataFrame(res,index=["slope","t_day","n","days"]).T
    # offsets for H=5, z1
    off={}
    for o in range(5):
        d=build(5,o); b,t,n,nd=clus_slope(d,"z1"); off[o]=(b,t,n)
        d2=d.dropna(subset=["z1"]).copy(); d2["q"]=pd.qcut(d2["z1"],5,labels=False)
    out["offsets_H5_z1"]=pd.DataFrame(off,index=["slope","t","n"]).T
    d=build(5).dropna(subset=["z1"])
    d["q"]=pd.qcut(d["z1"],5,labels=False)
    out["H5_z1_quint"]=d.groupby("q").agg(lo=("z1","min"),hi=("z1","max"),ex=("ex","mean"),n=("ex","size"))
    d["neg"]=d["z1"]<d["z1"].quantile(0.2)
    out["H5_lowz1_by_yr"]=d[d["neg"]].groupby("yr")["ex"].agg(["mean","count"])
    out["H5_lowz1_by_coin"]=d[d["neg"]].groupby("coin")["ex"].agg(["mean","count"])
    out["H5_lowz1_by_window"]=d[d["neg"]].groupby("w")["ex"].agg(["mean","count"])
    d3=build(3).dropna(subset=["z1"]); d3["q"]=pd.qcut(d3["z1"],5,labels=False)
    out["H3_z1_quint"]=d3.groupby("q").agg(lo=("z1","min"),hi=("z1","max"),ex=("ex","mean"),n=("ex","size"))
    # book on days after big down day
    return out
