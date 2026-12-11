def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];h=b["high"];l=b["low"];o=b["open"]
            rng=(h-l)
            b["ibs"]=(c-l)/rng.replace(0,np.nan)
            b["rr"]=rng/rng.rolling(20).mean()
            r1=c.pct_change()
            sd=r1.rolling(20).std()
            b["z1"]=r1/sd
            b["r3z"]=(c/c.shift(3)-1)/(sd*np.sqrt(3))
            b["r10z"]=(c/c.shift(10)-1)/(sd*np.sqrt(10))
            b["hi20"]=c/h.rolling(20).max()-1
            b["hi20z"]=b["hi20"]/sd
            b["vr"]=b["volume"]/b["volume"].rolling(20).mean()
            b["f2"]=c.shift(-2)/c-1
            b["f5"]=c.shift(-5)/c-1
            b["gap"]=(o/c.shift(1)-1)/sd
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["pos"]=np.arange(len(b))
            b["coin"]=coin;b["w"]=w
            b["rc"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            b["alloc"]=b["postRebalance_current_allocation"]
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    # drift per coin over all windows, 2-bar grid
    g=d[d["pos"]%2==0]
    drift=g.groupby("coin")["f2"].mean()
    d["u2"]=d["f2"]-d["coin"].map(drift)
    rc=d[d["rc"]&(d["pos"]%2==0)].dropna(subset=["u2"])
    out={}
    out["n_rc_grid"]=len(rc)
    def tab(col,q=5):
        x=rc.dropna(subset=[col]).copy()
        x["bin"]=pd.qcut(x[col],q,duplicates="drop")
        t=x.groupby("bin",observed=True)["u2"].agg(["mean","count","std"])
        t["t"]=t["mean"]/(t["std"]/np.sqrt(t["count"]))
        return t.round(4)
    for col in ["ibs","rr","z1","r3z","r10z","hi20z","vr","gap"]:
        out["u2 by "+col]=tab(col)
    out["u2 by weekday"]=rc.groupby("wd")["u2"].agg(["mean","count"]).round(4)
    out["u2 by year"]=rc.groupby(pd.to_datetime(rc["timestamp"]).dt.year)["u2"].agg(["mean","count"]).round(4)
    # book: active vs not
    act=d[d["rc"]&(d["alloc"].abs()>1e-6)]
    out["active n, mean f1 return short"]=pd.Series({"n":len(act),"mean_next1":(-(act["close"].shift(0)) ).count()})
    tr=[]
    for coin,ws in data["trades"].items():
        for w,t in ws.items():
            if len(t): tr.append(t.assign(coin=coin))
    if tr:
        T=pd.concat(tr)
        T["dur_d"]=T["duration_minutes"]/1440
        out["trades"]=pd.Series({"n":len(T),"mean_pl":T["profit_loss_percent"].mean(),"mean_net":T["net_profit_loss_percent"].mean(),"med_dur":T["dur_d"].median(),"mean_dur":T["dur_d"].mean(),"win":(T["net_profit_loss_percent"]>0).mean()}).round(4)
        out["trades by dur"]=T.groupby(pd.cut(T["dur_d"],[0,1.5,2.5,4,8,100]),observed=True)["net_profit_loss_percent"].agg(["mean","count"]).round(3)
    return out
