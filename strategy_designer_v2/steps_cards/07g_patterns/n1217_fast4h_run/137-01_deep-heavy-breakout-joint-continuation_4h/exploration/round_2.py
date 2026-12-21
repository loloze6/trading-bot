def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; h=b["high"]; l=b["low"]; v=b["volume"]
            rng=(h-l)
            mr=rng.shift(1).rolling(30,min_periods=20).mean()
            mv=v.shift(1).rolling(30,min_periods=20).mean()
            ph=h.shift(1).rolling(6).max(); pl=l.shift(1).rolling(6).min()
            ts=pd.to_datetime(b["timestamp"],utc=True).dt.tz_localize(None)
            d=pd.DataFrame({"coin":coin,"w":w,"ts":ts.values})
            d["depth"]=((c-ph)/mr).values
            d["ddepth"]=((pl-c)/mr).values
            d["vr"]=(v/mv).values
            d["r1"]=(c.pct_change()/(mr/c)).values
            d["f3"]=(c.shift(-3)/c-1).values
            d["pos"]=np.arange(len(b))
            d["trend"]=b["regime_trend"].values; d["agit"]=b["regime_agitation"].values
            d["volat"]=(mr/c).values
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    g3=D[D.pos%3==0].dropna(subset=["f3"]).copy()
    drift=g3.groupby("coin")["f3"].mean()
    g3["u3"]=g3["f3"]-g3["coin"].map(drift)
    g3["day"]=g3.ts.dt.floor("D")
    def stat(x):
        x=x.dropna(subset=["u3"])
        if len(x)<20: return pd.Series({"n":len(x),"days":np.nan,"mean_bp":np.nan,"t":np.nan})
        s=x.groupby("day")["u3"].sum(); D_=len(s)
        se=np.sqrt(D_/(D_-1)*(s**2).sum())/len(x)
        return pd.Series({"n":len(x),"days":D_,"mean_bp":x.u3.mean()*1e4,"t":x.u3.mean()/se})
    out={}
    out["all"]=stat(g3)
    bo=g3[g3.depth>0].dropna(subset=["vr"]).copy()
    bo["dq"]=pd.qcut(bo.depth,3,labels=False); bo["vq"]=pd.qcut(bo.vr,3,labels=False)
    out["bo_depth_x_vol"]=bo.groupby(["dq","vq"]).apply(stat)
    out["bo_by_regime"]=bo.groupby(["trend","agit"]).apply(stat)
    bd=g3[g3.ddepth>0].dropna(subset=["vr"]).copy()
    bd["dq"]=pd.qcut(bd.ddepth,3,labels=False); bd["vq"]=pd.qcut(bd.vr,3,labels=False)
    out["breakdown_depth_x_vol"]=bd.groupby(["dq","vq"]).apply(stat)
    out["breakdown_regime"]=bd.groupby(["trend","agit"]).apply(stat)
    g3["r1q"]=pd.qcut(g3.r1,10,labels=False,duplicates="drop")
    out["after_bar_ret_decile"]=g3.groupby("r1q").apply(stat)
    out["by_hour"]=g3.groupby(g3.ts.dt.hour).apply(stat)
    out["by_weekday"]=g3.groupby(g3.ts.dt.weekday).apply(stat)
    out["by_regime_all"]=g3.groupby(["trend","agit"]).apply(stat)
    g3["volq"]=g3.groupby("coin")["volat"].transform(lambda s: pd.qcut(s,5,labels=False,duplicates="drop"))
    out["by_vol_level"]=g3.groupby("volq").apply(stat)
    dd=[]
    for coin,ws in data["days"].items():
        for w,x in ws.items():
            b=data["bars"][coin][w]
            t=pd.to_datetime(b["timestamp"],utc=True).dt.tz_localize(None).dt.floor("D")
            last=b.groupby(t.values)[["regime_trend","regime_agitation"]].last()
            x=x.copy(); x["day"]=pd.to_datetime(x["day"],utc=True).dt.tz_localize(None).dt.floor("D")
            x=x.merge(last,left_on="day",right_index=True,how="left")
            x["tr"]=x["regime_trend"].shift(1); x["ag"]=x["regime_agitation"].shift(1)
            dd.append(x)
    DD=pd.concat(dd)
    out["book_by_regime"]=DD.groupby(["tr","ag"]).agg(n=("book_return","count"),book_bp=("book_return",lambda s:s.mean()*1e4),hold_bp=("coin_return",lambda s:s.mean()*1e4))
    return out
