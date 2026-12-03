def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=10
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        allg=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            fwd=c.shift(-H)/c-1
            allg.append(fwd.iloc[::H].dropna())
        drift[coin]=pd.concat(allg).mean() if allg else np.nan
        sd=pd.concat(allg).std()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); r=c.pct_change()
            v=b["volume"].astype(float)
            f=pd.DataFrame({
              "fwd":c.shift(-H)/c-1,
              "fwd5":c.shift(-5)/c-1,
              "r1s":r/r.rolling(20).std(),
              "r3s":(c/c.shift(3)-1)/r.rolling(20).std(),
              "r10s":(c/c.shift(10)-1)/r.rolling(20).std(),
              "r20":c/c.shift(20)-1,
              "dd20":c/c.rolling(20).max()-1,
              "vol20":r.rolling(20).std(),
              "volr":v/v.rolling(20).mean(),
              "range":(b["high"]-b["low"])/c,
              "clpos":(c-b["low"])/(b["high"]-b["low"]),
              "fc":b["forecast"].astype(float),
              "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
              "ra":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated"),
            })
            f["coin"]=coin; f["win"]=w
            f["u"]=-(f["fwd"]-drift[coin]); f["us"]=f["u"]/sd
            f["u5"]=-(f["fwd5"]-drift[coin]/2)
            g=f.iloc[::H]
            rows.append(g)
    d=pd.concat(rows); d=d[d["ra"]&d["fwd"].notna()]
    out={"n_grid_RA":len(d),"mean_short_unusual":d["u"].mean(),"t":stats.ttest_1samp(d["u"],0).statistic}
    def bucket(col,q=4):
        x=d[[col,"u","us"]].dropna()
        x["b"]=pd.qcut(x[col].rank(method="first"),q,labels=False)
        gg=x.groupby("b").agg(lo=(col,"min"),hi=(col,"max"),n=("u","size"),mean_u=("u","mean"),
             t=("u",lambda s: s.mean()/(s.std()/np.sqrt(len(s)))))
        sp=stats.spearmanr(x[col],x["u"])
        gg.loc["spearman_r"]=[sp.correlation,sp.pvalue,len(x),np.nan,np.nan]
        return gg
    for col in ["r1s","r3s","r10s","r20","dd20","vol20","volr","range","clpos"]:
        out["q_"+col]=bucket(col)
    out["by_weekday"]=d.groupby("wd")["u"].agg(["size","mean"])
    out["by_coin"]=d.groupby("coin")["u"].agg(["size","mean"])
    out["by_window"]=d.groupby("win")["u"].agg(["size","mean"])
    out["fc_neg_vs_zero"]=d.assign(neg=d["fc"]<0).groupby("neg")["u"].agg(["size","mean"])
    return out
