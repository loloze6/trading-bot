def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    coinmean={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].values
            idx=np.arange(0,len(c)-3,3)
            allr+=list(c[idx+3]/c[idx]-1)
        coinmean[coin]=np.mean(allr) if allr else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r=c.pct_change()
            vol=r.rolling(30,min_periods=15).std()
            f=pd.DataFrame({
              "coin":coin,"win":w,
              "fc":b["forecast"],
              "r1z":r/vol,
              "r3z":(c/c.shift(3)-1)/vol,
              "r14z":(c/c.shift(14)-1)/vol,
              "clv":(c-b["low"])/(b["high"]-b["low"]).replace(0,np.nan),
              "rngz":((b["high"]-b["low"])/c)/vol,
              "volu":b["volume"]/b["volume"].rolling(20,min_periods=10).mean(),
              "nearlow":(c/c.rolling(14,min_periods=10).min()-1)/vol,
              "vol30":vol,
              "volchg":vol/vol.shift(20),
              "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
              "fwd":c.shift(-3)/c-1,
              "fwd1":c.shift(-1)/c-1,
              "reg":(b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm"),
              "pos":np.arange(len(b)),
              "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            rows.append(f)
    D=pd.concat(rows)
    D=D[D.reg & (D.pos%3==0) & D.fwd.notna()].copy()
    D["ex"]=-(D.fwd-D.coin.map(coinmean))
    def tstat(g):
        s=g.groupby("day")["ex"].sum(); dev=g.groupby("day")["ex"].apply(lambda x:(x-g.ex.mean()).sum())
        m=g.ex.mean(); se=np.sqrt((dev**2).sum())/len(g)
        return pd.Series({"n":len(g),"mean%":100*m,"t":m/se if se>0 else np.nan})
    out={"all":tstat(D).to_frame().T}
    for feat in ["fc","r1z","r3z","r14z","clv","rngz","volu","nearlow","vol30","volchg"]:
        d=D[D[feat].notna()].copy()
        d["q"]=pd.qcut(d[feat].rank(method="first"),5,labels=False)
        out[feat]=d.groupby("q").apply(tstat)
    out["weekday"]=D.groupby("wd").apply(tstat)
    out["coin"]=D.groupby("coin").apply(tstat)
    out["window"]=D.groupby("win").apply(tstat)
    # spearman correlations of features with ex
    cor={}
    for feat in ["fc","r1z","r3z","r14z","clv","rngz","volu","nearlow","vol30","volchg"]:
        d=D[[feat,"ex"]].dropna(); rho,p=stats.spearmanr(d[feat],d.ex); cor[feat]=(round(rho,4),round(p,4),len(d))
    out["spearman"]=pd.DataFrame(cor,index=["rho","p","n"]).T
    return out
