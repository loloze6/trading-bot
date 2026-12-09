def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.copy()
            b["ts"]=pd.to_datetime(b["timestamp"],utc=True)
            b=b.sort_values("ts").reset_index(drop=True)
            b["r1"]=b["close"].shift(-1)/b["close"]-1
            b["r3"]=b["close"].shift(-3)/b["close"]-1
            b["past1"]=b["close"]/b["close"].shift(1)-1
            b["past5"]=b["close"]/b["close"].shift(5)-1
            b["vz"]=b["past1"].rolling(30,min_periods=20).std()
            b["vol90"]=b["past1"].rolling(60,min_periods=30).std()
            b["vrat"]=b["volume"]/b["volume"].rolling(28,min_periods=14).mean().shift(1)
            b["rng"]=(b["high"]-b["low"])/b["close"]
            b["rngz"]=b["rng"]/b["rng"].rolling(30,min_periods=20).mean().shift(1)
            b["clpos"]=(b["close"]-b["low"])/(b["high"]-b["low"]).replace(0,np.nan)
            b["pos"]=np.arange(len(b))
            b["coin"]=coin; b["win"]=w
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    d["date"]=d["ts"].dt.floor("D")
    d["dom"]=d["ts"].dt.day
    nextday=d["ts"]+pd.Timedelta(days=1)
    d["last"]=(nextday.dt.day==1)
    d["wd"]=d["ts"].dt.weekday
    d["reg"]=d["regime_trend"].astype(str)+" "+d["regime_agitation"].astype(str)
    # coin normal drift per day and per 3d (non-overlap)
    m1=d.groupby("coin")["r1"].mean()
    g3=d[d["pos"]%3==0]
    m3=g3.groupby("coin")["r3"].mean()
    d["x1"]=d["r1"]-d["coin"].map(m1)
    d["x3"]=d["r3"]-d["coin"].map(m3)
    d["z1"]=d["x1"]/d["vz"]
    def summ(df,col,key):
        out=[]
        for k,g in df.groupby(key):
            g=g.dropna(subset=[col])
            if len(g)<10: continue
            s=g.groupby("date")[col].sum(); n=g.groupby("date")[col].count()
            mu=g[col].mean()
            dev=(g[col]-mu).groupby(g["date"]).sum()
            se=np.sqrt((dev**2).sum())/len(g)
            out.append({"k":k,"n":len(g),"days":g["date"].nunique(),"mean_bps":mu*1e4,"t":mu/se if se>0 else np.nan})
        return pd.DataFrame(out).set_index("k").round(2)
    res={}
    d["tom"]=np.where(d["last"],"last",np.where(d["dom"]<=4,"d"+d["dom"].astype(str),np.where(d["dom"]>=25,"late","mid")))
    res["next-day excess by day of month class"]=summ(d,"x1","tom")
    d["tomr"]=np.where(d["last"],"last",np.where(d["dom"]<=3,"d"+d["dom"].astype(str),"other"))
    # return ON the day (past1) by class: realised day return
    d["xon"]=d["past1"]-d["coin"].map(m1)
    res["same-day excess by dom class"]=summ(d,"xon","tomr")
    res["next-day excess by weekday"]=summ(d,"x1","wd")
    res["next-day excess by regime"]=summ(d,"x1","reg")
    d["p1q"]=d.groupby("coin")["z1"].transform(lambda s: pd.qcut(s.rank(method="first"),5,labels=False))
    d["pz"]=d["past1"]/d["vz"]
    d["pzq"]=pd.qcut(d["pz"].rank(method="first"),5,labels=False)
    g3=d[d["pos"]%3==0]
    res["3d excess (grid) by past-day move quintile"]=summ(g3,"x3","pzq")
    d["vrq"]=pd.qcut(d["vrat"].rank(method="first"),5,labels=False)
    g3=d[d["pos"]%3==0]
    res["3d excess (grid) by volume ratio quintile"]=summ(g3,"x3","vrq")
    d["rzq"]=pd.qcut(d["rngz"].rank(method="first"),5,labels=False)
    g3=d[d["pos"]%3==0]
    res["3d excess (grid) by range ratio quintile"]=summ(g3,"x3","rzq")
    d["cpq"]=pd.qcut(d["clpos"].rank(method="first"),5,labels=False)
    g3=d[d["pos"]%3==0]
    res["3d excess (grid) by close position quintile"]=summ(g3,"x3","cpq")
    d["p5q"]=pd.qcut((d["past5"]/d["vz"]).rank(method="first"),5,labels=False)
    g3=d[d["pos"]%3==0]
    res["3d excess (grid) by 5d move quintile"]=summ(g3,"x3","p5q")
    # first of month: volume ratio vs 3d excess
    f=d[(d["dom"]==1)].dropna(subset=["x3","vrat"])
    f["vb"]=pd.qcut(f["vrat"].rank(method="first"),3,labels=False)
    res["first of month 3d excess by vol ratio tercile"]=summ(f,"x3","vb")
    act=d[d["forecast"]!=0]
    res["active bars: dom counts"]=act["dom"].value_counts().head(5)
    res["active forecast side share long"]=float((act["forecast"]>0).mean())
    return res
