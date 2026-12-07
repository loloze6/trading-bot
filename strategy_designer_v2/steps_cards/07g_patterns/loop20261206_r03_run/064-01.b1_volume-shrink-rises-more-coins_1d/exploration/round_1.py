def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    drift={}
    for coin,wins in data["bars"].items():
        allr=[]
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values
            n=len(b)
            idx=np.arange(0,n-H,H)
            allr+=list(c[idx+H]/c[idx]-1)
        drift[coin]=np.mean(allr) if allr else np.nan
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"]; v=b["volume"]
            ret=c.pct_change()
            f=pd.DataFrame({
                "r1":ret,
                "r5":c/c.shift(5)-1,
                "r20":c/c.shift(20)-1,
                "dh20":c/c.rolling(20).max()-1,
                "sd20":ret.rolling(20).std(),
                "sd5_20":ret.rolling(5).std()/ret.rolling(20).std(),
                "clv":(c-b["low"])/(b["high"]-b["low"]).replace(0,np.nan),
                "vspike":v/v.rolling(20).mean(),
                "vr":b.get("debug_info.components.vol_shrink.last_history_value"),
                "fc":b["forecast"],
                "alloc":b["postRebalance_current_allocation"],
            })
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            f["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            f["fwd"]=c.shift(-H)/c-1
            f["inreg"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            f["coin"]=coin; f["win"]=w
            f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            g=f.iloc[np.arange(0,len(f)-H,H)]
            rows.append(g)
    D=pd.concat(rows)
    D["ex"]=D["fwd"]-D["coin"].map(drift)
    out={}
    R=D[D.inreg].dropna(subset=["ex"])
    out["n_inreg_cases"]=len(R)
    out["mean_ex_inreg"]=R["ex"].mean()
    out["mean_ex_outreg"]=D[~D.inreg]["ex"].mean()
    def tq(col,q=5):
        x=R.dropna(subset=[col])
        x=x.assign(qq=pd.qcut(x[col].rank(method="first"),q,labels=False))
        g=x.groupby("qq")["ex"].agg(["count","mean","std"])
        g["t"]=g["mean"]/(g["std"]/np.sqrt(g["count"]))
        g["xmean"]=x.groupby("qq")[col].mean()
        sp=stats.spearmanr(x[col],x["ex"])
        g.loc["spear_rho"]=[len(x),sp[0],np.nan,sp[1],np.nan]
        return g.round(4)
    for col in ["vr","r5","r20","dh20","sd20","sd5_20","clv","vspike","r1"]:
        out["q_"+col]=tq(col)
    w=R.groupby("wd")["ex"].agg(["count","mean"]); out["weekday"]=w.round(4)
    out["by_year"]=R.groupby("yr")["ex"].agg(["count","mean"]).round(4)
    out["by_coin"]=R.groupby("coin")["ex"].agg(["count","mean"]).round(4)
    return out
