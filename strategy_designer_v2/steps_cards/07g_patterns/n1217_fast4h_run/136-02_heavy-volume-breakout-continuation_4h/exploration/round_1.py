def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,wd in data["bars"].items():
        for w,b in wd.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; h=b["high"].values; v=b["volume"].values; o=b["open"].values
            ph=pd.Series(h).shift(1).rolling(6).max().values
            vm=pd.Series(v).shift(1).rolling(30).mean().values
            ret1=pd.Series(c).pct_change().values
            sd=pd.Series(ret1).shift(0).rolling(30).std().values
            n=len(b)
            for H in (3,6):
                idx=np.arange(0,n-H,H)
                for i in idx:
                    rows.append(dict(coin=coin,w=w,H=H,i=i,ts=b["timestamp"].iloc[i],
                        fwd=c[i+H]/c[i]-1, brk=c[i]>ph[i] if not np.isnan(ph[i]) else np.nan,
                        depth=(c[i]/ph[i]-1)/sd[i] if (not np.isnan(ph[i]) and sd[i]>0) else np.nan,
                        vr=v[i]/vm[i] if vm[i]>0 else np.nan, body=(c[i]/o[i]-1)/sd[i] if sd[i]>0 else np.nan,
                        rng=(c[i]-b["low"].iloc[i])/(h[i]-b["low"].iloc[i]) if h[i]>b["low"].iloc[i] else np.nan,
                        tr=b["regime_trend"].iloc[i],ag=b["regime_agitation"].iloc[i],
                        f=b["forecast"].iloc[i]))
    d=pd.DataFrame(rows)
    d["ts"]=pd.to_datetime(d["ts"]); d["day"]=d["ts"].dt.floor("D"); d["hour"]=d["ts"].dt.hour
    d["year"]=d["ts"].dt.year
    d["ex"]=d["fwd"]-d.groupby(["coin","H"])["fwd"].transform("mean")
    def stat(g):
        s=g.groupby("day")["ex"].sum(); dm=g.groupby("day")["ex"].count()
        m=g["ex"].mean(); 
        dev=s-m*dm
        se=np.sqrt((dev**2).sum())/len(g) if len(g)>1 else np.nan
        return pd.Series({"n":len(g),"days":len(s),"mean%":m*100,"t":m/se if se>0 else np.nan})
    out={}
    d3=d[d.H==3].dropna(subset=["vr","brk"])
    B=d3[d3.brk==True].copy()
    B["vrq"]=pd.qcut(B["vr"],6)
    out["brk by vol ratio sextile 3bar"]=B.groupby("vrq").apply(stat)
    NB=d3[d3.brk==False].copy(); NB["vrq"]=pd.qcut(NB["vr"],5)
    out["non-brk by vr quintile"]=NB.groupby("vrq").apply(stat)
    Bh=B[B.vr>1].copy()
    out["heavy brk by regime"]=Bh.groupby(["tr","ag"]).apply(stat)
    out["light brk by regime"]=B[B.vr<=1].groupby(["tr","ag"]).apply(stat)
    Bh["dq"]=pd.qcut(Bh["depth"],5); out["heavy brk by depth quintile"]=Bh.groupby("dq").apply(stat)
    Bh["rq"]=pd.qcut(Bh["rng"],4,duplicates="drop"); out["heavy brk by close-in-range"]=Bh.groupby("rq").apply(stat)
    out["heavy brk by hour"]=Bh.groupby("hour").apply(stat)
    out["heavy brk by year"]=Bh.groupby("year").apply(stat)
    d6=d[d.H==6].dropna(subset=["vr","brk"]); B6=d6[d6.brk==True].copy(); B6["vrq"]=pd.qcut(B6["vr"],5)
    out["brk 6bar by vr quintile"]=B6.groupby("vrq").apply(stat)
    # heavy-volume down bars (body negative) non breakout
    hv=d3[(d3.vr>2)].copy(); hv["bq"]=pd.qcut(hv["body"],5)
    out["vr>2 bars by body quintile"]=hv.groupby("bq").apply(stat)
    out["all bars by regime"]=d3.groupby(["tr","ag"]).apply(stat)
    # book by regime
    br=[]
    for coin,wd in data["bars"].items():
        for w,b in wd.items():
            bb=b.copy(); bb["day"]=pd.to_datetime(bb["timestamp"]).dt.floor("D")
            last=bb.groupby("day").last()[["regime_trend","regime_agitation"]]
            dd=data["days"][coin][w].copy(); dd["day"]=pd.to_datetime(dd["day"]).dt.floor("D")
            dd=dd.set_index("day").join(last.shift(1))
            br.append(dd)
    br=pd.concat(br).dropna(subset=["book_return"])
    out["book daily by prev regime"]=br.groupby(["regime_trend","regime_agitation"]).agg(n=("book_return","size"),mean_bps=("book_return",lambda x:x.mean()*1e4),coin_bps=("coin_return",lambda x:x.mean()*1e4))
    return out
