def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; h=b["high"]; l=b["low"]
            lr=np.log(c).diff()
            b["sd20"]=lr.rolling(20,min_periods=10).std()
            b["r1z"]=lr/b["sd20"]
            b["clv"]=(c-l)/(h-l)
            b["rng"]=(h-l)/c
            b["f1"]=c.shift(-1)/c-1
            b["f2"]=c.shift(-2)/c-1
            b["coin"]=coin; b["win"]=w; b["i"]=np.arange(len(b))
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            b["inreg"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    dr=B.groupby("coin")["f1"].mean()
    B["x1"]=B["f1"]-B.coin.map(dr)
    G=B[B.inreg][["r1z","clv","rng","x1","f1","day","win","coin","yr"]].dropna().copy()
    out={}
    # day-clustered t for bottom quintile mean
    cut=G.r1z.quantile(0.2)
    lo=G[G.r1z<=cut]
    s=lo.groupby("day")["x1"].sum(); n=len(lo); m=lo.x1.mean()
    se=np.sqrt(((lo.x1-m).groupby(lo.day).sum()**2).sum())/n
    out["bottom_q_clustered"]=f"mean {m:.4f} t {m/se:.2f} n {n} days {lo.day.nunique()} total_move {lo.f1.mean():.4f}"
    out["bottom_by_window"]=lo.groupby("win")["x1"].agg(["size","mean"]).round(4)
    out["bottom_by_coin"]=lo.groupby("coin")["x1"].agg(["size","mean"]).round(4)
    out["bottom_by_year"]=lo.groupby("yr")["x1"].agg(["size","mean"]).round(4)
    # grading within negative r1z: terciles of negative values
    neg=G[G.r1z<0].copy()
    neg["q"]=pd.qcut(neg.r1z.rank(method="first"),4,labels=False)
    t=neg.groupby("q").agg(lo=("r1z","min"),hi=("r1z","max"),n=("x1","size"),m=("x1","mean"),sd=("x1","std"))
    t["t"]=t.m/(t.sd/np.sqrt(t.n)); out["neg_r1z_quartiles"]=t.drop(columns="sd").round(4)
    # joint regression r1z + clv, clustered
    X=np.column_stack([np.ones(len(G)),G.r1z.values,G.clv.values]); Y=G.x1.values
    beta=np.linalg.lstsq(X,Y,rcond=None)[0]; e=Y-X@beta
    XtXi=np.linalg.inv(X.T@X)
    S=pd.DataFrame(X*e[:,None]).groupby(G.day.values).sum().values
    V=XtXi@(S.T@S)@XtXi; tt=beta/np.sqrt(np.diag(V))
    out["joint_r1z_clv"]=pd.DataFrame({"beta":beta,"t":tt},index=["c","r1z","clv"]).round(4)
    # big fall split by clv
    lo2=lo.copy(); lo2["lowclose"]=lo2.clv<0.3
    out["bottom_by_lowclose"]=lo2.groupby("lowclose")["x1"].agg(["size","mean"]).round(4)
    # day 2 after bottom quintile (f2 - f1 part)
    out["bottom_f2_mean"]=float(lo.merge(G[[]],left_index=True,right_index=True).shape[0])
    lo3=B.loc[lo.index]
    out["bottom_f2_total"]=float(lo3.f2.mean())
    return out
