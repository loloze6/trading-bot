def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            s20=r.rolling(20,min_periods=15).std()
            hl=(b["high"]-b["low"]).replace(0,np.nan)
            r5=c/c.shift(5)-1
            d=pd.DataFrame({"coin":coin,"w":int(str(w)[1:]),"ts":pd.to_datetime(b["timestamp"]),"r":r,"z":r/s20,
                "z5":r5/(s20*np.sqrt(5)),
                "nxt":c.shift(-1)/c-1,"tr":b["regime_trend"].astype(str),"ag":b["regime_agitation"].astype(str),
                "cp":(b["close"]-b["low"])/hl,"wid":(b["high"]-b["low"])/c.shift(1)/s20})
            rows.append(d)
    D=pd.concat(rows)
    drift=D.groupby("coin")["r"].mean()
    D["ex"]=D["nxt"]-D["coin"].map(drift)
    D["day"]=D["ts"].dt.floor("D")
    def slope(g,x):
        g=g.dropna(subset=[x,"ex"])
        if len(g)<30: return pd.Series({"n":len(g),"slope_bps":np.nan,"t":np.nan})
        X=g[x]-g[x].mean(); y=g["ex"]
        b=(X*y).sum()/(X*X).sum(); a=y.mean()-b*g[x].mean()
        res=y-a-b*g[x]
        sc=(X*res).groupby(g["day"]).sum()
        G=len(sc); se=np.sqrt((sc**2).sum()*G/(G-1))/(X*X).sum()
        return pd.Series({"n":len(g),"days":G,"slope_bps":b*1e4,"t":b/se})
    out={}
    D["reg"]=D["tr"]+"_"+D["ag"]
    D["era"]=pd.cut(D["w"],[0,6,12,18],labels=["w1-6","w7-12","w13-18"])
    for x in ["z","z5","cp","wid"]:
        out["slope_"+x+"_by_reg"]=D.groupby("reg").apply(lambda g: slope(g,x))
        out["slope_"+x+"_by_era"]=D.groupby("era",observed=True).apply(lambda g: slope(g,x))
    out["slope_z_all"]=slope(D,"z")
    out["slope_cp_all"]=slope(D,"cp")
    # close position graded among down days only
    dn=D[D.z<-0.5]
    out["cp_on_down_by_era"]=dn.groupby("era",observed=True).apply(lambda g: slope(g,"cp"))
    out["cp_on_down_by_reg"]=dn.groupby("reg").apply(lambda g: slope(g,"cp"))
    out["cp_on_down_by_coin"]=dn.groupby("coin").apply(lambda g: slope(g,"cp"))
    out["z_by_coin"]=D.groupby("coin").apply(lambda g: slope(g,"z"))
    return out
