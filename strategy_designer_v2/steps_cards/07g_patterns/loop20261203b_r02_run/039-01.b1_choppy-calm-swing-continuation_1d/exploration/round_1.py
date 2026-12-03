def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]
            r=c.pct_change()
            b["r1"]=r
            b["r5p"]=c/c.shift(5)-1
            b["r20p"]=c/c.shift(20)-1
            b["vol20"]=r.rolling(20).std()
            b["vol60"]=r.rolling(60).std()
            b["volratio"]=b["vol20"]/b["vol60"]
            b["scaled20"]=b["r20p"]/b["vol20"]
            b["scaled5"]=b["r5p"]/b["vol20"]
            hi=b["high"].rolling(20).max(); lo=b["low"].rolling(20).min()
            b["rangepos"]=(c-lo)/(hi-lo)
            b["clv"]=(c-b["low"])/(b["high"]-b["low"])
            b["f5"]=c.shift(-5)/c-1
            b["f1"]=c.shift(-1)/c-1
            b["pos"]=b["postRebalance_current_allocation"]
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["i"]=np.arange(len(b))
            b["coin"]=coin; b["w"]=w
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    allgrid=d[(d.i%5==0)&d.f5.notna()]
    drift=allgrid.groupby("coin").f5.mean()
    usual=allgrid.groupby("coin").f5.std()
    d["ex5"]=d.f5-d.coin.map(drift)
    cc=d[(d.regime_trend=="choppy")&(d.regime_agitation=="calm")]
    g=cc[(cc.i%5==0)&cc.f5.notna()].copy()
    out={}
    out["n grid cc"]=len(g)
    out["mean f5 cc"]=g.f5.mean()
    out["mean ex5 cc, t"]=f"{g.ex5.mean():.4f} t {stats.ttest_1samp(g.ex5,0).statistic:.2f}"
    def q(col,k=5):
        x=g.dropna(subset=[col,"ex5"]).copy()
        x["q"]=pd.qcut(x[col],k,labels=False,duplicates="drop")
        res=x.groupby("q").agg(n=("ex5","size"),lo=(col,"min"),hi=(col,"max"),ex5=("ex5","mean"),f5=("f5","mean"))
        res["t"]=x.groupby("q").ex5.apply(lambda s: s.mean()/(s.std()/np.sqrt(len(s))))
        return res
    for col in ["scaled20","scaled5","r1","rangepos","clv","volratio","vol20","r20p"]:
        out["q "+col]=q(col)
    out["by weekday cc daily f1"]=cc.groupby("wd").f1.agg(["size","mean"])
    # book days in cc
    dd=[]
    for coin,ws in data["days"].items():
        for w,t in ws.items():
            t=t.copy(); t["coin"]=coin;t["w"]=w; dd.append(t)
    D=pd.concat(dd)
    out["book ret by coin mean,n"]=D.groupby("coin").book_return.agg(["mean","std","size"])
    out["book ret by window"]=D.groupby("w").book_return.agg(["mean","size"])
    # trades
    tr=[]
    for coin,ws in data["trades"].items():
        for w,t in ws.items():
            t=t.copy();t["coin"]=coin;tr.append(t)
    T=pd.concat(tr)
    out["trades by side"]=T.groupby("side").net_profit_loss_percent.agg(["size","mean","median"])
    return out
