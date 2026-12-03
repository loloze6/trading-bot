import pandas as pd, numpy as np

def explore(data):
    H=[3]
    drift={}
    for coin,ws in data["bars"].items():
        vals=[]
        for w,b in ws.items():
            c=b["close"].values
            idx=np.arange(0,len(c)-3,3)
            vals+=list(c[idx+3]/c[idx]-1)
        drift[coin]=np.mean(vals)
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            vol30=r.rolling(30,min_periods=20).std()
            fc_=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")
            g=(fc_!=fc_.shift()).cumsum()
            f=pd.DataFrame({
                "s7":(c/c.shift(7)-1)/(vol30*np.sqrt(7)),
                "dh20":(c/c.rolling(20).max()-1)/vol30,
                "wid":((b["high"]-b["low"])/c)/vol30,
                "wid3":(((b["high"]-b["low"])/c).rolling(3).mean())/vol30,
                "age":fc_.groupby(g).cumcount().astype(float),
                "inreg":fc_,
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "yr":pd.to_datetime(b["timestamp"]).dt.year,
                "fc":b["forecast"],
            })
            idx=np.arange(0,len(c)-3,3)
            sub=f.iloc[idx].copy()
            sub["ex"]=-(c.values[idx+3]/c.values[idx]-1-drift[coin])
            sub["coin"]=coin; sub["w"]=w; sub["wn"]=int(w[1:])
            rows.append(sub)
    d=pd.concat(rows); d=d[d.inreg].copy()
    out={}
    def slope(x,feat):
        x=x.dropna(subset=[feat,"ex"])
        z=(x[feat]-x[feat].mean())/x[feat].std()
        X=np.column_stack([np.ones(len(x)),z.values]); y=x["ex"].values
        beta=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@beta
        XtXi=np.linalg.inv(X.T@X)
        S=np.zeros((2,2))
        for _,gi in pd.Series(range(len(x)),index=x["day"].values).groupby(level=0):
            ii=gi.values; s=(X[ii]*e[ii,None]).sum(0); S+=np.outer(s,s)
        V=XtXi@S@XtXi
        return pd.Series({"n":len(x),"slope%/sd":100*beta[1],"t":beta[1]/np.sqrt(V[1,1])})
    feats=["s7","dh20","wid","wid3","age"]
    out["slopes all"]=pd.DataFrame({f:slope(d,f) for f in feats}).T
    early=d[d.wn<=10]; late=d[d.wn>10]
    out["slopes w<=10"]=pd.DataFrame({f:slope(early,f) for f in feats}).T
    out["slopes w>10"]=pd.DataFrame({f:slope(late,f) for f in feats}).T
    out["slopes BTC+LTC"]=pd.DataFrame({f:slope(d[d.coin.isin(["BTCUSD","LTCUSD"])],f) for f in feats}).T
    out["slopes others"]=pd.DataFrame({f:slope(d[~d.coin.isin(["BTCUSD","LTCUSD"])],f) for f in feats}).T
    # only cases with s7<0 (falls)
    out["slopes s7<0"]=pd.DataFrame({f:slope(d[d.s7<0],f) for f in feats}).T
    def clt(x):
        g=x.groupby("day")["ex"]; n=len(x); m=x["ex"].mean()
        se=np.sqrt(((g.sum()-g.count()*m)**2).sum())/n
        return pd.Series({"n":n,"days":g.ngroups,"mean%":100*m,"t":m/se if se>0 else np.nan})
    out["wid tercile by year"]=d.dropna(subset=["wid"]).assign(q=lambda x: pd.qcut(x.wid,3,labels=False)).groupby(["q"]).apply(clt)
    out["age>40 by coin"]=d[d.age>40].groupby("coin").apply(clt)
    out["age<=40 by coin"]=d[d.age<=40].groupby("coin").apply(clt)
    out["age>40 by window"]=d[d.age>40].groupby("w").apply(clt)
    return out
