def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; h=b["high"]; l=b["low"]
            b["r1"]=c.pct_change(); b["r2"]=c.pct_change(2)
            b["clv"]=(c-l)/(h-l)
            lr=np.log(c).diff()
            b["sd20"]=lr.rolling(20,min_periods=10).std()
            b["r1z"]=lr/b["sd20"]
            b["gap"]=b["open"]/c.shift(1)-1
            for H in (1,2,3,5):
                b[f"f{H}"]=c.shift(-H)/c-1
            b["pos"]=b["postRebalance_current_allocation"]
            b["coin"]=coin; b["win"]=w; b["i"]=np.arange(len(b))
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["inreg"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    out={}
    def slope(d,xcol,ycol):
        d=d[[xcol,ycol,"day"]].dropna()
        X=d[xcol].values; Y=d[ycol].values
        Xc=X-X.mean(); beta=(Xc*(Y-Y.mean())).sum()/(Xc**2).sum()
        e=Y-Y.mean()-beta*Xc
        s=pd.Series(Xc*e).groupby(d["day"].values).sum()
        se=np.sqrt((s**2).sum())/(Xc**2).sum()
        return beta, beta/se, len(d)
    res=[]
    for H in (1,2,3,5):
        grid=B[(B.i%H)==0]
        dr=grid.groupby("coin")[f"f{H}"].mean()
        B[f"x{H}"]=B[f"f{H}"]-B.coin.map(dr)
        G=B[((B.i%H)==0)&B.inreg]
        for x in ["r1","r1z","r2","clv","gap"]:
            bt,t,n=slope(G,x,f"x{H}")
            res.append([H,x,n,bt,t])
    out["slopes"]=pd.DataFrame(res,columns=["H","x","n","beta","t"]).round(4)
    # r1z quintiles at H=1 (every bar, independent at H=1)
    G=B[B.inreg][["r1z","x1","day"]].dropna().copy()
    G["q"]=pd.qcut(G.r1z.rank(method="first"),5,labels=False)
    t=G.groupby("q").agg(lo=("r1z","min"),hi=("r1z","max"),n=("x1","size"),m=("x1","mean"),sd=("x1","std"))
    t["t"]=t.m/(t.sd/np.sqrt(t.n)); out["r1z_q_H1"]=t.drop(columns="sd").round(4)
    # outside regime comparison for r1z, H=1
    O=B[~B.inreg]
    bt,tt,n=slope(O,"r1z","x1"); out["outside_r1z_H1"]=f"beta {bt:.5f} t {tt:.2f} n {n}"
    # book: in-regime days, position vs next-day coin return
    D=B[B.inreg&B.pos.notna()]
    D2=D.assign(g=D.pos*D.f1)
    out["book_in_pos_share"]=float((D.pos>0).mean())
    out["gain_by_window"]=D2.groupby("win")["g"].agg(["size","mean","sum"]).round(4)
    big=D2.dropna(subset=["g"]).sort_values("g")
    out["worst20_r1z_clv"]=big.head(20)[["r1z","clv"]].mean().round(3)
    out["best20_r1z_clv"]=big.tail(20)[["r1z","clv"]].mean().round(3)
    return out
