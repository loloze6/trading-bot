def explore(data):
    import numpy as np, pandas as pd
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
            b["r10z"]=(c/c.shift(10)-1)/(sd*np.sqrt(10))
            b["vr"]=b["volume"]/b["volume"].rolling(20).mean()
            b["f1"]=c.shift(-1)/c-1
            b["f2"]=c.shift(-2)/c-1
            b["f4"]=c.shift(-4)/c-1
            b["pos"]=np.arange(len(b))
            b["coin"]=coin;b["w"]=w
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["rc"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            b["alloc"]=b["postRebalance_current_allocation"]
            b["palloc"]=b["alloc"].shift(1)
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    g2=d[d["pos"]%2==0];dr2=g2.groupby("coin")["f2"].mean()
    g4=d[d["pos"]%4==0];dr4=g4.groupby("coin")["f4"].mean()
    d["u2"]=d["f2"]-d["coin"].map(dr2)
    d["u4"]=d["f4"]-d["coin"].map(dr4)
    rc=d[d["rc"]&(d["pos"]%2==0)].dropna(subset=["u2","ibs","rr","vr","z1"]).copy()
    out={}
    def dt(x,col="u2"):
        s=x.groupby("day")[col].sum()
        n=len(s)
        if n<3: return np.nan
        return s.mean()/(s.std()/np.sqrt(n))*1.0
    def summ(x,col="u2"):
        return pd.Series({"mean":x[col].mean(),"n":len(x),"days":x["day"].nunique(),"t_day":dt(x,col)})
    # cross tabs
    rc["ibs_hi"]=rc["ibs"]>=0.68
    rc["up"]=rc["z1"]>0
    rc["vlow"]=rc["vr"]<0.8
    rc["wide"]=rc["rr"]>1.5
    res={}
    for k,x in rc.groupby(["ibs_hi","vlow"]): res[str(k)]=summ(x)
    out["ibs_hi x vlow"]=pd.DataFrame(res).T.round(4)
    res={}
    for k,x in rc.groupby(["up","vlow"]): res[str(k)]=summ(x)
    out["up x vlow"]=pd.DataFrame(res).T.round(4)
    res={}
    for k,x in rc.groupby(["ibs_hi","wide"]): res[str(k)]=summ(x)
    out["ibs_hi x wide"]=pd.DataFrame(res).T.round(4)
    # graded: among up days, volume quintiles
    up=rc[rc["up"]].copy()
    up["vb"]=pd.qcut(up["vr"],4)
    out["up days: u2 by vr quartile"]=up.groupby("vb",observed=True).apply(summ).round(4)
    # high close days: u2 by vr quartile
    hi=rc[rc["ibs_hi"]].copy()
    hi["vb"]=pd.qcut(hi["vr"],4)
    out["ibs_hi: u2 by vr quartile"]=hi.groupby("vb",observed=True).apply(summ).round(4)
    # low vol up day per window & per coin
    sub=rc[rc["up"]&rc["vlow"]]
    out["up&vlow by coin"]=sub.groupby("coin")["u2"].agg(["mean","count"]).round(4)
    out["up&vlow by year"]=sub.groupby(pd.to_datetime(sub["timestamp"]).dt.year)["u2"].agg(["mean","count"]).round(4)
    # 4 day horizon
    rc4=d[d["rc"]&(d["pos"]%4==0)].dropna(subset=["u4","vr","z1"]).copy()
    out["u4 up&vlow vs rest"]=pd.DataFrame({"up&vlow":summ(rc4[(rc4["z1"]>0)&(rc4["vr"]<0.8)],"u4"),"rest":summ(rc4[~((rc4["z1"]>0)&(rc4["vr"]<0.8))],"u4")}).T.round(4)
    # book: active days next-day short return by entry condition
    a=d[d["rc"]&(d["alloc"].abs()>1e-6)].dropna(subset=["f1"])
    a=a.assign(g=-a["f1"]*a["alloc"].abs())
    out["book active by vr<0.8"]=a.groupby(a["vr"]<0.8)["g"].agg(["mean","count"]).round(5)
    # trades: 1-day trades cause
    tr=[]
    for coin,ws in data["trades"].items():
        for w,t in ws.items():
            if len(t): tr.append(t.assign(coin=coin))
    T=pd.concat(tr);T["dur_d"]=T["duration_minutes"]/1440
    out["trades by entry_regime x short"]=T.groupby([T["entry_regime"],T["dur_d"]<1.5])["net_profit_loss_percent"].agg(["mean","count"]).round(3)
    out["trades exit_forecast zero share by dur"]=T.groupby(T["dur_d"]<1.5).apply(lambda x: pd.Series({"exitf0":(x["exit_forecast"]==0).mean(),"pl":x["profit_loss_percent"].mean()})).round(3)
    return out
