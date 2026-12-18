def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=20
    rows=[]; grid=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            sd=r1.rolling(20).std()
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b))})
            df["z1"]=r1/sd
            df["z1lag2"]=df["z1"].shift(2)
            df["z2"]=(c/c.shift(2)-1)/sd
            df["z5"]=(c/c.shift(5)-1)/(sd*np.sqrt(5))
            df["z20"]=(c/c.shift(20)-1)/(sd*np.sqrt(20))
            df["fwd"]=c.shift(-H)/c-1
            df["fwd5"]=c.shift(-5)/c-1
            df["reg"]=b["regime_trend"].astype(str)+" "+b["regime_agitation"].astype(str)
            df["trend"]=b["regime_trend"].astype(str)
            df["alloc"]=b["postRebalance_current_allocation"]
            df["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            df["cell"]=df["pos"]//H
            rows.append(df)
    a=pd.concat(rows,ignore_index=True)
    g=a[a["pos"]%H==0].dropna(subset=["fwd"])
    drift=g.groupby("coin")["fwd"].mean()
    usual=g.groupby("coin")["fwd"].std()
    a["un"]=a["fwd"]-a["coin"].map(drift)
    a["str"]=a["un"]/a["coin"].map(usual)
    out={}
    # events: sharp fall 2 days ago
    ev=a[(a["z1lag2"]<=-2)].dropna(subset=["un"])
    ev=ev.sort_values("pos").groupby(["coin","w","cell"]).head(1)
    ev["recov"]=pd.cut(ev["z2"],[-99,-1,0,1,99])
    def summ(d,col="un"):
        x=d[col]; n=len(x)
        return pd.Series({"n":n,"mean":x.mean(),"t":x.mean()/(x.std()/np.sqrt(n)) if n>2 else np.nan})
    out["sharpfall_by_trend_recov"]=ev.groupby(["trend","recov"]).apply(summ).round(4)
    out["sharpfall_by_reg"]=ev.groupby("reg").apply(summ).round(4)
    # all grid bars: fwd unusual by regime and by z20 quintile
    g=a[a["pos"]%H==0].dropna(subset=["un","z20"]).copy()
    out["grid_by_reg"]=g.groupby("reg").apply(summ).round(4)
    g["q20"]=pd.qcut(g["z20"],5,labels=False)
    out["grid_trend_by_z20q"]=g.groupby(["trend","q20"]).apply(summ).round(4)
    g["q5"]=pd.qcut(g["z5"],5,labels=False)
    out["grid_trend_by_z5q"]=g.groupby(["trend","q5"]).apply(summ).round(4)
    # spearman z20 vs un within regimes
    sp={}
    for r,d in g.groupby("reg"):
        if len(d)>30:
            s=stats.spearmanr(d["z20"],d["un"]); sp[r]=(len(d),round(s[0],3),round(s[1],4))
    out["spearman_z20_un_by_reg"]=pd.DataFrame(sp,index=["n","rho","p"]).T
    # weekday daily returns in falling calm
    dd=a.copy(); dd["r"]=dd.groupby(["coin","w"])["z1"].shift(-1)
    out["next_day_z_by_weekday_trend"]=dd.dropna(subset=["r"]).groupby(["trend","wd"])["r"].agg(["count","mean"]).unstack(0).round(3)
    # book positions
    pos=a[a["alloc"].abs()>1e-6]
    out["position_bars_by_reg"]=pos.groupby("reg").size()
    out["coins_events"]=ev.groupby("coin").size()
    return out
