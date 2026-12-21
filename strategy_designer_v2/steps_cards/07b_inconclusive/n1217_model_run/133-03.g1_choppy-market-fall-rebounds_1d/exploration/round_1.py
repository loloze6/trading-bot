def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].astype(float).reset_index(drop=True)
            allr.append(c.pct_change())
        mu1=pd.concat(allr).mean()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            s=r.rolling(60,min_periods=30).std()
            df=pd.DataFrame({"coin":coin,"w":w,"day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                             "pos":np.arange(len(b)),"r":r,"z":-r/s,"trend":b["regime_trend"],"ag":b["regime_agitation"],
                             "alloc":b["postRebalance_current_allocation"]})
            for h in [1,2,3,5,10]:
                df[f"f{h}"]=c.shift(-h)/c-1
            df["mu1"]=mu1
            rows.append(df)
    d=pd.concat(rows,ignore_index=True)
    # drift per coin per h from grid
    for h in [1,2,3,5,10]:
        g=d[d.pos%h==0].groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"]=d[f"f{h}"]-d.coin.map(g)
    def tday(sub,col):
        s=sub.dropna(subset=[col]).groupby("day")[col].sum()
        cnt=sub.dropna(subset=[col]).groupby("day")[col].size()
        n=cnt.sum()
        if n<5: return pd.Series({"n":n,"mean":np.nan,"t":np.nan})
        m=s.sum()/n
        dev=(sub.dropna(subset=[col]).assign(dv=lambda x:x[col]-m).groupby("day")["dv"].sum())
        se=np.sqrt((dev**2).sum())/n
        return pd.Series({"n":n,"days":len(s),"mean%":m*100,"t":m/se})
    ch=d[(d.trend=="choppy")&d.z.notna()]
    down=ch[ch.z>0].copy()
    up=ch[ch.z<0].copy()
    out={}
    hz=pd.DataFrame({f"h{h}":tday(down[down.pos%h==0],f"x{h}") for h in [1,2,3,5,10]}).T
    out["down choppy excess by horizon"]=hz
    out["up choppy excess (long) by horizon"]=pd.DataFrame({f"h{h}":tday(up[up.pos%h==0],f"x{h}") for h in [1,2,3,5,10]}).T
    down["q"]=pd.qcut(down.z,5,labels=False)
    out["down by z quintile h1"]=down.groupby("q").apply(lambda s:pd.concat([tday(s,"x1"),pd.Series({"zmean":s.z.mean()})]))
    out["down by z quintile h3"]=down[down.pos%3==0].groupby("q").apply(lambda s:tday(s,"x3"))
    out["down by agitation h1"]=down.groupby("ag").apply(lambda s:tday(s,"x1"))
    out["down by coin h1"]=down.groupby("coin").apply(lambda s:tday(s,"x1"))
    out["down by window h1"]=down.groupby("w").apply(lambda s:tday(s,"x1"))
    out["down by year h1"]=down.groupby(down.day.dt.year).apply(lambda s:tday(s,"x1"))
    out["down by agitation x zq h1"]=down.groupby(["ag","q"]).apply(lambda s:tday(s,"x1"))
    # all trends: down days by trend
    dd=d[(d.z>0)]
    out["down days by trend h1"]=dd.groupby("trend").apply(lambda s:tday(s,"x1"))
    return out
