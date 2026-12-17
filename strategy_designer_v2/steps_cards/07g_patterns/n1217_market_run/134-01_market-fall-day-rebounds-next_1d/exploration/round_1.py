def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]
            d=pd.DataFrame({"coin":coin,"win":w,"ts":pd.to_datetime(b["timestamp"])})
            d["r1"]=c.shift(-1)/c-1
            d["own"]=c/c.shift(1)-1
            d["own3"]=c/c.shift(3)-1
            m=b["market_return"].astype(float)
            d["m"]=m
            d["z"]=m/m.abs().shift(1).rolling(30,min_periods=20).mean()
            d["mprev"]=m.shift(1)
            d["ownvol"]=d["own"].rolling(30,min_periods=20).std()
            d["trend"]=b["regime_trend"]; d["agit"]=b["regime_agitation"]
            d["fc"]=b["forecast"]; d["pos"]=b["postRebalance_current_allocation"]
            d["rng"]=(b["high"]-b["low"])/c
            d["clv"]=(c-b["low"])/(b["high"]-b["low"])
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    D=D.dropna(subset=["r1"])
    mu=D.groupby("coin")["r1"].transform("mean")
    D["ex"]=D["r1"]-mu
    D["day"]=D["ts"].dt.floor("D")
    def ct(s):
        g=s.groupby(D.loc[s.index,"day"]).sum()
        n=len(g)
        if n<5: return (np.nan,n)
        m=s.mean(); 
        dev=(s-m).groupby(D.loc[s.index,"day"]).sum()
        se=np.sqrt((dev**2).sum())/len(s)
        return (m/se if se>0 else np.nan, n)
    def tab(key):
        out=[]
        for k,g in D.dropna(subset=[key]).groupby(key,observed=True):
            t,n=ct(g["ex"])
            out.append({key:str(k),"n":len(g),"days":n,"mean_ex%":g["ex"].mean()*100,"t_day":t})
        return pd.DataFrame(out)
    res={}
    D["zbin"]=pd.qcut(D["z"],10)
    res["by market z decile"]=tab("zbin")
    D["ownbin"]=pd.qcut(D["own"],10)
    res["by own return decile"]=tab("ownbin")
    D["rel"]=D["own"]-D["m"]
    fall=D[D["m"]<0].copy()
    fall["relbin"]=pd.qcut(fall["rel"],5)
    o=[]
    for k,g in fall.groupby("relbin",observed=True):
        t,n=ct(g["ex"]); o.append({"rel":str(k),"n":len(g),"mean_ex%":g["ex"].mean()*100,"t":t})
    res["market fall days: own minus market quintile"]=pd.DataFrame(o)
    D["reg"]=D["trend"].astype(str)+" "+D["agit"].astype(str)
    o=[]
    for k,g in D.groupby("reg"):
        for lab,gg in [("fall",g[g["z"]<-1]),("rise",g[g["z"]>1]),("all",g)]:
            t,n=ct(gg["ex"]) if len(gg)>10 else (np.nan,0)
            o.append({"reg":k,"set":lab,"n":len(gg),"mean_ex%":gg["ex"].mean()*100,"t":t})
    res["regime x market z>|1|"]=pd.DataFrame(o)
    D["wd"]=D["ts"].dt.dayofweek
    res["weekday"]=tab("wd")
    D["year"]=D["ts"].dt.year
    o=[]
    for k,g in D.groupby("year"):
        gg=g[g["z"]<-1]; t,n=ct(gg["ex"]) if len(gg)>10 else (np.nan,0)
        o.append({"year":k,"n_fall":len(gg),"ex_fall%":gg["ex"].mean()*100,"t":t,"ex_all%":g["ex"].mean()*100})
    res["year big fall"]=pd.DataFrame(o)
    D["clvbin"]=pd.qcut(D["clv"],5)
    res["close location quintile"]=tab("clvbin")
    D["rngz"]=D["rng"]/D.groupby(["coin","win"])["rng"].transform(lambda s:s.shift(1).rolling(30,min_periods=20).mean())
    D["rngbin"]=pd.qcut(D["rngz"],5)
    res["range vs 30d mean quintile"]=tab("rngbin")
    D["o3"]=pd.qcut(D["own3"],5)
    res["own 3d return quintile"]=tab("o3")
    return res
