def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r1=c.pct_change()
            sd=r1.rolling(30,min_periods=20).std().shift(1)
            tc=b["trade_count"].replace(0,np.nan)
            size=b["volume"]/tc
            d=pd.DataFrame({"coin":coin,"win":w,
                "z":r1/sd,"r1":r1,
                "cnt":np.log(tc/tc.rolling(30,min_periods=20).mean().shift(1)),
                "sz":np.log(size/size.rolling(30,min_periods=20).mean().shift(1)),
                "rng":(b["high"]-b["low"])/c/sd,
                "clv":(c-b["low"])/(b["high"]-b["low"]).replace(0,np.nan),
                "f2":c.shift(-2)/c-1,"f5":c.shift(-5)/c-1,
                "fc":b["forecast"],"tr":b["regime_trend"],"ag":b["regime_agitation"],
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday})
            d["pos"]=np.arange(len(d))
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    drift=D[D.pos%2==0].groupby("coin")["f2"].mean()
    D["u2"]=D["f2"]-D["coin"].map(drift)
    G=D[(D.pos%2==0)].dropna(subset=["u2","z","cnt","sz"])
    out={}
    def summ(g,col="u2"):
        x=g[col].dropna()
        return pd.Series({"n":len(x),"mean%":100*x.mean(),"t":x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan})
    G["zq"]=pd.qcut(G["z"],10,labels=False)
    out["u2 by move decile"]=G.groupby("zq").apply(summ)
    fall=G[G.z<0]
    fall=fall.assign(cq=pd.qcut(fall["cnt"],4,labels=False),sq=pd.qcut(fall["sz"],4,labels=False))
    out["falls: count quartile x size quartile mean%"]=fall.pivot_table(index="cq",columns="sq",values="u2",aggfunc="mean")*100
    out["falls: count quartile"]=fall.groupby("cq").apply(summ)
    out["falls: size quartile"]=fall.groupby("sq").apply(summ)
    rise=G[G.z>0]
    rise=rise.assign(sq=pd.qcut(rise["sz"],4,labels=False),cq=pd.qcut(rise["cnt"],4,labels=False))
    out["rises: size quartile"]=rise.groupby("sq").apply(summ)
    out["rises: count quartile"]=rise.groupby("cq").apply(summ)
    big=G[G.z<-1]
    out["falls z<-1 by regime"]=big.groupby(["tr","ag"]).apply(summ)
    out["all by regime"]=G.groupby(["tr","ag"]).apply(summ)
    out["signal days fc>0 by regime"]=G[G.fc>0].groupby(["tr","ag"]).apply(summ)
    G["fq"]=pd.qcut(G.loc[G.fc>0,"fc"],4,labels=False)
    out["signal by forecast quartile"]=G[G.fc>0].groupby("fq").apply(summ)
    out["falls z<-1 by close location tercile"]=big.groupby(pd.qcut(big["clv"],3,labels=False)).apply(summ)
    out["all by weekday"]=G.groupby("wd").apply(summ)
    out["falls z<-1 by window"]=big.groupby("win").apply(summ)
    return out
