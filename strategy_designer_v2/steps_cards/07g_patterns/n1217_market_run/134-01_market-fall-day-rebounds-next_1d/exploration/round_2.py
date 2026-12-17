def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]
            d=pd.DataFrame({"coin":coin,"win":w,"ts":pd.to_datetime(b["timestamp"])})
            d["r1"]=c.shift(-1)/c-1
            d["r3"]=c.shift(-3)/c-1
            d["own"]=c/c.shift(1)-1
            m=b["market_return"].astype(float); d["m"]=m
            d["z"]=m/m.abs().shift(1).rolling(30,min_periods=20).mean()
            d["sd"]=d["own"].shift(1).rolling(30,min_periods=20).std()
            d["ownz"]=d["own"]/d["sd"]
            rng=(b["high"]-b["low"])/c
            d["rngz"]=rng/rng.shift(1).rolling(30,min_periods=20).mean()
            d["clv"]=(c-b["low"])/(b["high"]-b["low"])
            d["trend"]=b["regime_trend"].astype(str); d["agit"]=b["regime_agitation"].astype(str)
            d["pos3"]=(np.arange(len(d))%3==0)
            rows.append(d)
    D=pd.concat(rows,ignore_index=True).dropna(subset=["r1"])
    D["ex"]=D["r1"]-D.groupby("coin")["r1"].transform("mean")
    D["ex3"]=D["r3"]-D.groupby("coin")["r3"].transform("mean")
    D["day"]=D["ts"].dt.floor("D")
    def ct(s):
        dd=D.loc[s.index,"day"]; m=s.mean()
        dev=(s-m).groupby(dd).sum(); se=np.sqrt((dev**2).sum())/len(s)
        return m/se if se>0 else np.nan, dd.nunique()
    def summ(sub,col="ex"):
        s=sub[col].dropna()
        if len(s)<15: return {"n":len(s),"mean%":np.nan,"t":np.nan,"days":0}
        t,n=ct(s); return {"n":len(s),"mean%":s.mean()*100,"t":t,"days":n}
    res={}
    # own z graded
    D["ownzbin"]=pd.qcut(D["ownz"],10)
    res["own z decile (ex next day)"]=pd.DataFrame([dict(bin=str(k),**summ(g)) for k,g in D.groupby("ownzbin",observed=True)])
    # own large fall split by market
    big=D[D["ownz"]<-1.5]
    o=[]
    for lab,g in [("market z<-1",big[big["z"]<-1]),("market z>=-1",big[big["z"]>=-1])]:
        o.append(dict(set=lab,**summ(g)))
    for k,g in big.groupby(pd.qcut(big["ownz"],3),observed=True): o.append(dict(set="ownz "+str(k),**summ(g)))
    res["own z<-1.5 splits"]=pd.DataFrame(o)
    res["own z<-1.5 by window"]=pd.DataFrame([dict(win=k,**summ(g)) for k,g in big.groupby("win")])
    res["own z<-1.5 by regime"]=pd.DataFrame([dict(reg=k,**summ(g)) for k,g in big.groupby(big["trend"]+" "+big["agit"])])
    # wide day split by close location
    wide=D[D["rngz"]>1.3]
    o=[]
    for k,g in wide.groupby(pd.qcut(wide["clv"],3),observed=True): o.append(dict(clv=str(k),**summ(g)))
    for k,g in wide.groupby(pd.qcut(wide["rngz"],3),observed=True): o.append(dict(clv="rngz "+str(k),**summ(g)))
    res["wide day splits"]=pd.DataFrame(o)
    # market fall graded within choppy agitated & falling agitated vs others, 1d and 3d
    o=[]
    D["reg"]=D["trend"]+" "+D["agit"]
    for reg in ["choppy agitated","falling agitated","choppy unknown","rising agitated","falling calm","choppy calm","rising calm"]:
        g=D[(D["reg"]==reg)&(D["m"]<0)]
        if len(g)<30: continue
        for k,gg in g.groupby(pd.qcut(g["z"],3),observed=True):
            o.append(dict(reg=reg,zbin=str(k),**summ(gg)))
    res["market fall terciles by regime"]=pd.DataFrame(o)
    # falling calm after market rise: short?
    fc=D[(D["reg"]=="falling calm")&(D["m"]>0)]
    res["falling calm market up terciles"]=pd.DataFrame([dict(zbin=str(k),**summ(g)) for k,g in fc.groupby(pd.qcut(fc["z"],3),observed=True)])
    res["falling calm market z>1 by window"]=pd.DataFrame([dict(win=k,**summ(g)) for k,g in D[(D["reg"]=="falling calm")&(D["z"]>1)].groupby("win")])
    return res
