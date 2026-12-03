def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            depth=(c/c.shift(30)-1)/(r.rolling(20).std()*np.sqrt(30))
            fwd3=c.shift(-3)/c-1
            fwd7=c.shift(-7)/c-1
            ret1=c/c.shift(1)-1
            ret7=c/c.shift(7)-1
            vol30=r.rolling(30).std()
            fp=b.get("debug_info.components.fall.post_pipeline_value")
            for i in range(0,len(b),3):
                rows.append(dict(coin=coin,w=w,i=i,depth=depth[i],fwd3=fwd3[i],fwd7=fwd7[i],
                    fp=fp[i] if fp is not None else np.nan,fc=b["forecast"].iloc[i],
                    ret7=ret7[i],year=pd.to_datetime(b["timestamp"].iloc[i]).year,
                    day=pd.to_datetime(b["timestamp"].iloc[i]).floor("D")))
    d=pd.DataFrame(rows)
    d=d.dropna(subset=["fwd3"])
    drift=d.groupby("coin")["fwd3"].mean()
    d["ex3"]=d["fwd3"]-d["coin"].map(drift)
    d["short3"]=-d["ex3"]
    def summ(g,col="short3"):
        x=g[col].dropna()
        return pd.Series(dict(n=len(x),mean=x.mean(),t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan))
    out={}
    neg=d[d.depth<0].copy()
    neg["dbin"]=pd.cut(neg.depth,[-10,-2,-1.5,-1,-0.6,-0.3,0])
    out["raw depth bins (short excess 3d)"]=neg.groupby("dbin").apply(summ)
    pos=d[d.depth>=0].copy(); pos["dbin"]=pd.cut(pos.depth,[0,0.5,1,1.5,10])
    out["positive depth bins"]=pos.groupby("dbin").apply(summ)
    neg["fpbin"]=pd.cut(neg.fp,[-100,-15,-10,-5,-2,0.001])
    out["post_pipeline bins"]=neg.groupby("fpbin").apply(summ)
    out["by coin depth<0"]=neg.groupby("coin").apply(summ)
    out["by year depth<0"]=neg.groupby("year").apply(summ)
    out["by window depth<0"]=neg.groupby("w").apply(summ)
    # 7 day
    drift7=d.groupby("coin")["fwd7"].mean()
    neg["short7"]=-(neg.fwd7-neg.coin.map(drift7))
    out["raw depth bins 7d"]=neg.groupby("dbin").apply(lambda g: summ(g,"short7"))
    out["corr depth vs short3"]=float(stats.spearmanr(neg.depth,neg.short3,nan_policy="omit")[0])
    return out
