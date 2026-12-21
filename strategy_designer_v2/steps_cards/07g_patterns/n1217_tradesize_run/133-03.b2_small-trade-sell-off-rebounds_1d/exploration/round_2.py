def explore(data):
    import pandas as pd, numpy as np
    def qc(x,n):
        return pd.qcut(x.rank(method="first"),n,labels=False)
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r1=c.pct_change()
            sd=r1.rolling(30,min_periods=20).std().shift(1)
            tc=b["trade_count"].replace(0,np.nan)
            size=b["volume"]/tc
            d=pd.DataFrame({"coin":coin,"win":w,
                "z":r1/sd,
                "cnt":np.log(tc/tc.rolling(30,min_periods=20).mean().shift(1)),
                "sz":np.log(size/size.rolling(30,min_periods=20).mean().shift(1)),
                "vol":np.log(b["volume"]/b["volume"].rolling(30,min_periods=20).mean().shift(1)),
                "rng":(b["high"]-b["low"])/c/sd,
                "clv":(c-b["low"])/(b["high"]-b["low"]).replace(0,np.nan),
                "f2":c.shift(-2)/c-1,
                "fc":b["forecast"],"tr":b["regime_trend"],"ag":b["regime_agitation"],
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D")})
            d["pos"]=np.arange(len(d))
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    G=D[D.pos%2==0].copy()
    drift=G.groupby("coin")["f2"].mean()
    G["u2"]=G["f2"]-G["coin"].map(drift)
    G=G.dropna(subset=["u2","z","cnt","sz"])
    def summ(g):
        x=g[["u2","day"]].dropna()
        if len(x)<5: return pd.Series({"n":len(x),"mean%":np.nan,"tday":np.nan})
        m=x.u2.mean(); s=(x.u2-m).groupby(x.day).sum(); k=len(s)
        se=np.sqrt((s**2).sum()*k/(k-1))/len(x)
        return pd.Series({"n":len(x),"days":k,"mean%":100*m,"tday":m/se})
    out={}
    def safe(name,f):
        try: out[name]=f()
        except Exception as e: out[name]="err "+str(e)[:80]
    safe("u2 by move decile",lambda:G.groupby(qc(G.z,10)).apply(summ))
    fall=G[G.z<0].copy(); fall["cq"]=qc(fall.cnt,4); fall["sq"]=qc(fall.sz,4); fall["vq"]=qc(fall.vol,4)
    safe("falls cnt q x size q mean%",lambda:fall.pivot_table(index="cq",columns="sq",values="u2",aggfunc="mean")*100)
    safe("falls by count q",lambda:fall.groupby("cq").apply(summ))
    safe("falls by size q",lambda:fall.groupby("sq").apply(summ))
    safe("falls by volume q",lambda:fall.groupby("vq").apply(summ))
    rise=G[G.z>0].copy(); rise["cq"]=qc(rise.cnt,4); rise["sq"]=qc(rise.sz,4)
    safe("rises by size q",lambda:rise.groupby("sq").apply(summ))
    safe("rises by count q",lambda:rise.groupby("cq").apply(summ))
    big=G[G.z<-1].copy()
    safe("falls z<-1 by regime",lambda:big.groupby(["tr","ag"]).apply(summ))
    safe("falls z<-1 by clv tercile",lambda:big.groupby(qc(big.clv,3)).apply(summ))
    safe("falls z<-1 by range tercile",lambda:big.groupby(qc(big.rng,3)).apply(summ))
    safe("all by regime",lambda:G.groupby(["tr","ag"]).apply(summ))
    sig=G[G.fc>0].copy()
    safe("signal by regime",lambda:sig.groupby(["tr","ag"]).apply(summ))
    safe("signal by forecast q",lambda:sig.groupby(qc(sig.fc,4)).apply(summ))
    safe("signal by z q",lambda:sig.groupby(qc(sig.z,4)).apply(summ))
    safe("falls z<-1 no signal vs signal",lambda:big.groupby(big.fc>0).apply(summ))
    safe("all by weekday",lambda:G.groupby("wd").apply(summ))
    safe("falls z<-1 by window",lambda:big.groupby("win").apply(summ))
    big2=G[G.z>1].copy()
    safe("rises z>1 by regime",lambda:big2.groupby(["tr","ag"]).apply(summ))
    safe("rises z>1 by size tercile",lambda:big2.groupby(qc(big2.sz,3)).apply(summ))
    return out
