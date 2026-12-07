def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].values
            idx=np.arange(0,len(c)-H,H)
            allr+=list(c[idx+H]/c[idx]-1)
        drift[coin]=np.mean(allr) if allr else 0
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            sd=r.rolling(20).std()
            f=pd.DataFrame({
                "r1z":r/sd,
                "r5z":(c/c.shift(5)-1)/(sd*np.sqrt(5)),
                "r20z":(c/c.shift(20)-1)/(sd*np.sqrt(20)),
                "dhi20":(c/c.rolling(20).max()-1)/sd,
                "clv":(c-b["low"])/(b["high"]-b["low"]),
                "rangez":(b["high"]/b["low"]-1)/sd,
                "volratio":sd/r.rolling(90).std(),
                "dlow10":(c/b["low"].rolling(10).min()-1)/sd,
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
            })
            f["fwd"]=c.shift(-H)/c-1-drift[coin]
            f["reg"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            f["pos"]=b["postRebalance_current_allocation"]
            f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["coin"]=coin; f["w"]=w
            f=f.iloc[np.arange(0,len(f),H)]
            rows.append(f)
    D=pd.concat(rows).dropna(subset=["fwd"])
    R=D[D.reg]
    out={"n_reg_cases":len(R),"mean_fwd_reg":R.fwd.mean(),"t_reg":stats.ttest_1samp(R.fwd,0).statistic,
         "mean_fwd_other":D[~D.reg].fwd.mean()}
    for col in ["r1z","r5z","r20z","dhi20","clv","rangez","volratio","dlow10"]:
        x=R.dropna(subset=[col])
        q=pd.qcut(x[col],5,labels=False,duplicates="drop")
        g=x.groupby(q).fwd.agg(["count","mean","std"])
        g["t"]=g["mean"]/(g["std"]/np.sqrt(g["count"]))
        g["xmid"]=x.groupby(q)[col].median()
        rho=stats.spearmanr(x[col],x.fwd)
        g.loc["rho"]=[len(x),rho.correlation,np.nan,np.nan,rho.pvalue]
        out[col]=g.round(4)
    g=R.groupby("wd").fwd.agg(["count","mean","std"]); g["t"]=g["mean"]/(g["std"]/np.sqrt(g["count"]))
    out["weekday"]=g.round(4)
    g=R.groupby("w").fwd.agg(["count","mean"]); out["by_window"]=g.round(4)
    g=R.groupby("coin").fwd.agg(["count","mean"]); out["by_coin"]=g.round(4)
    return out
