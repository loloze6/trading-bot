def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.copy()
            b["ts"]=pd.to_datetime(b["timestamp"],utc=True)
            b=b.sort_values("ts").reset_index(drop=True)
            b["r1"]=b["close"].shift(-1)/b["close"]-1
            b["r3"]=b["close"].shift(-3)/b["close"]-1
            b["r4"]=b["close"].shift(-4)/b["close"]-1
            b["past1"]=b["close"]/b["close"].shift(1)-1
            b["vz"]=b["past1"].rolling(30,min_periods=20).std()
            # same weekday volume ratio, 12 prior weeks
            sw=sum(b["volume"].shift(7*k) for k in range(1,13))/12
            b["swr"]=b["volume"]/sw
            b["clpos"]=(b["close"]-b["low"])/(b["high"]-b["low"]).replace(0,np.nan)
            b["pos"]=np.arange(len(b))
            b["coin"]=coin; b["win"]=w
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    d["date"]=d["ts"].dt.floor("D")
    d["dom"]=d["ts"].dt.day
    d["last"]=((d["ts"]+pd.Timedelta(days=1)).dt.day==1)
    d["reg"]=d["regime_trend"].astype(str)+" "+d["regime_agitation"].astype(str)
    m1=d.groupby("coin")["r1"].mean()
    g3=d[d["pos"]%3==0]; m3=g3.groupby("coin")["r3"].mean()
    d["x1"]=d["r1"]-d["coin"].map(m1)
    d["x3"]=d["r3"]-d["coin"].map(m3)
    d["x4"]=d["r4"]-d["coin"].map(m1)*4
    def summ(df,col,key):
        out=[]
        for k,g in df.groupby(key):
            g=g.dropna(subset=[col])
            if len(g)<10: continue
            mu=g[col].mean()
            dev=(g[col]-mu).groupby(g["date"]).sum()
            se=np.sqrt((dev**2).sum())/len(g)
            out.append({"k":k,"n":len(g),"days":g["date"].nunique(),"mean_bps":mu*1e4,"t":mu/se if se>0 else np.nan})
        return pd.DataFrame(out).set_index("k").round(2)
    res={}
    # turn of month window: from close of day before last day, 4 days (last, d1,d2,d3)
    d["tm_entry"]=d["last"].shift(-1).fillna(False) & (d["coin"]==d["coin"].shift(-1)) & (d["win"]==d["win"].shift(-1))
    res["4d excess from close before last day (one per month)"]=summ(d[d["tm_entry"]],"x4","tm_entry")
    # volume vs same weekday by dom class
    d["cls"]=np.where(d["last"],"last",np.where(d["dom"]<=3,"d"+d["dom"].astype(str),"other"))
    v=d.dropna(subset=["swr"]).copy(); v["lswr"]=np.log(v["swr"])
    res["log same-weekday volume ratio by dom class"]=summ(v,"lswr","cls")
    # first of month: forecast side and 3d outcome
    f=d[d["dom"]==1].dropna(subset=["x3","swr"]).copy()
    f["sb"]=pd.qcut(f["swr"].rank(method="first"),4,labels=False)
    res["d1 3d excess by same-wd vol ratio quartile"]=summ(f,"x3","sb")
    f["fs"]=np.sign(f["forecast"])
    res["d1 3d excess by forecast sign"]=summ(f,"x3","fs")
    # close position low quintile by regime, grid
    d["cpq"]=pd.qcut(d["clpos"].rank(method="first"),5,labels=False)
    g3=d[(d["pos"]%3==0)&(d["cpq"]==0)]
    res["low close 3d excess by regime"]=summ(g3,"x3","reg")
    g3b=d[(d["pos"]%3==0)&(d["cpq"]==4)]
    res["high close 3d excess by regime"]=summ(g3b,"x3","reg")
    # book days: largest gains/losses context
    dd=[]
    for coin,wins in data["days"].items():
        for w,x in wins.items():
            x=x.copy(); x["coin"]=coin; dd.append(x)
    dd=pd.concat(dd,ignore_index=True)
    dd["day"]=pd.to_datetime(dd["day"],utc=True)
    bk=dd.groupby("day")["book_return"].mean().dropna()
    nz=bk[bk!=0]
    res["book nonzero days count, mean bps, share>0"]=pd.Series({"n":len(nz),"mean_bps":nz.mean()*1e4,"share_pos":(nz>0).mean()})
    res["book nonzero days by day of month"]=nz.groupby(nz.index.day).agg(["count","mean"]).mul([1,1e4]).round(2)
    tr=[]
    for coin,wins in data["trades"].items():
        for w,t in wins.items():
            if len(t): tr.append(t)
    tr=pd.concat(tr,ignore_index=True)
    res["trades by side: n, mean pl%, mean net%"]=tr.groupby("side")[["profit_loss_percent","net_profit_loss_percent"]].agg(["count","mean"]).round(3)
    return res
