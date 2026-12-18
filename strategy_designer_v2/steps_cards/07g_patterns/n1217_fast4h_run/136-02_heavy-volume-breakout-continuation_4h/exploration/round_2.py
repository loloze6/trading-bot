def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,wd in data["bars"].items():
        for w,b in wd.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; h=b["high"].values; l=b["low"].values; v=b["volume"].values; o=b["open"].values
            ph=pd.Series(h).shift(1).rolling(6).max().values
            vm=pd.Series(v).shift(1).rolling(30).mean().values
            r1=pd.Series(c).pct_change()
            sd=r1.rolling(30).std().values
            ts=pd.to_datetime(b["timestamp"])
            n=len(b)
            for i in range(31,n-3):
                if not (c[i]>ph[i]): continue
                rows.append(dict(coin=coin,w=w,ts=ts.iloc[i],fwd=c[i+3]/c[i]-1,
                    fwd6=(c[i+6]/c[i]-1) if i+6<n else np.nan,
                    vr=v[i]/vm[i] if vm[i]>0 else np.nan,
                    depth=(c[i]/ph[i]-1)/sd[i] if sd[i]>0 else np.nan,
                    rng=(c[i]-l[i])/(h[i]-l[i]) if h[i]>l[i] else np.nan,
                    tr=b["regime_trend"].iloc[i],ag=b["regime_agitation"].iloc[i]))
    d=pd.DataFrame(rows)
    d["day"]=d["ts"].dt.floor("D"); d["hour"]=d["ts"].dt.hour; d["year"]=d["ts"].dt.year
    # drift: mean 3-bar return over all bars per coin (non-overlap grid)
    dr={}
    for coin,wd in data["bars"].items():
        rr=[]
        for w,b in wd.items():
            c=b["close"].values; idx=np.arange(0,len(c)-3,3); rr+=list(c[idx+3]/c[idx]-1)
        dr[coin]=np.mean(rr)
    d["ex"]=d["fwd"]-d["coin"].map(dr)
    def stat(g):
        s=g.groupby("day")["ex"].sum(); dm=g.groupby("day")["ex"].count(); m=g["ex"].mean()
        se=np.sqrt(((s-m*dm)**2).sum())/len(g) if len(g)>1 else np.nan
        return pd.Series({"n":len(g),"days":len(s),"mean%":m*100,"t":m/se if se>0 else np.nan})
    out={}
    # each hour: bars of same hour are 24h apart, 12h horizon -> non-overlapping within hour
    H=d[d.vr>1].copy()
    out["heavy brk by hour (all bars)"]=H.groupby("hour").apply(stat)
    out["light brk by hour"]=d[d.vr<=1].groupby("hour").apply(stat)
    H["vq"]=pd.qcut(H["vr"],3)
    out["heavy brk hour x vr tercile"]=H.groupby(["hour","vq"]).apply(stat)
    out["heavy brk hour12-16 vs others by year"]=H.assign(us=H.hour.isin([12,16])).groupby(["year","us"]).apply(stat)
    out["heavy brk hour12/16 vs others by coin"]=H.assign(us=H.hour.isin([12,16])).groupby(["coin","us"]).apply(stat)
    H["rq"]=pd.qcut(H["rng"],4,duplicates="drop")
    out["heavy brk close-in-range (all)"]=H.groupby("rq").apply(stat)
    L=d.copy(); L["vq"]=pd.qcut(L["vr"],8)
    out["all brk by vr octile"]=L.groupby("vq").apply(stat)
    out["heavy brk by trend"]=H.groupby("tr").apply(stat)
    return out
