def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    rec = []
    for coin, ws in bars.items():
        allr = np.concatenate([ (b["close"].values[1:]/b["close"].values[:-1]-1) for b in ws.values()])
        mu = np.nanmean(allr)
        allr3=[]
        for b in ws.values():
            c=b["close"].values
            for i in range(0,len(c)-3,3): allr3.append(c[i+3]/c[i]-1)
        mu3=np.mean(allr3) if allr3 else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; rng=(b["high"]-b["low"])
            ratio = rng.rolling(3).mean()/rng.rolling(20).mean()-1
            r20 = c/c.shift(20)-1
            hi20=b["high"].rolling(20).max(); lo20=b["low"].rolling(20).min()
            loc20=(c-lo20)/(hi20-lo20)
            r5=c/c.shift(5)-1
            nxt = c.shift(-1)/c-1
            fwd3=c.shift(-3)/c-1
            pos = b["postRebalance_current_allocation"].fillna(0)
            reg = (b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            for i in range(len(b)-1):
                if reg.iloc[i] and pos.iloc[i]>0:
                    rows.append(dict(coin=coin,w=w,pos=pos.iloc[i],gain=pos.iloc[i]*nxt.iloc[i],
                        drift=pos.iloc[i]*mu,ratio=ratio.iloc[i],r20=r20.iloc[i],loc=loc20.iloc[i],r5=r5.iloc[i]))
            for i in range(0,len(b),3):
                if reg.iloc[i] and not np.isnan(fwd3.iloc[i]) and not np.isnan(loc20.iloc[i]):
                    rec.append(dict(coin=coin,ex=fwd3.iloc[i]-mu3,fwd=fwd3.iloc[i],r20=r20.iloc[i],
                                    loc=loc20.iloc[i],r5=r5.iloc[i],ratio=ratio.iloc[i]))
    d=pd.DataFrame(rows)
    d["timing"]=d.gain-d.drift
    out["held days: gain, drift, timing by coin"]=d.groupby("coin")[["gain","drift","timing"]].agg(["sum","count"])
    for col in ["ratio","r20","loc","r5"]:
        d["q"]=pd.qcut(d[col],3,labels=False,duplicates="drop")
        out[f"held days by {col} tercile"]=d.groupby("q").agg(n=("gain","size"),x=(col,"mean"),gain=("gain","mean"),timing=("timing","mean"))
    s=pd.DataFrame(rec)
    res=[]
    for col in ["r20","loc","r5","ratio"]:
        sub=s.dropna(subset=[col])
        lr=stats.linregress(sub[col],sub.ex)
        res.append(dict(x=col,n=len(sub),slope=lr.slope,t=lr.slope/lr.stderr))
        sub2=sub[sub.r20>0]
        lr=stats.linregress(sub2[col],sub2.ex)
        res.append(dict(x=col+" | r20>0",n=len(sub2),slope=lr.slope,t=lr.slope/lr.stderr))
    out["grid h3 slopes on excess"]=pd.DataFrame(res)
    s["locq"]=pd.qcut(s["loc"],4,labels=False)
    out["grid h3 excess by loc20 quartile"]=s.groupby("locq").agg(n=("ex","size"),loc=("loc","mean"),ex=("ex","mean"),
        t=("ex",lambda x:x.mean()/(x.std()/np.sqrt(len(x)))))
    out["grid h3 excess by coin"]=s.groupby("coin").ex.agg(["size","mean"])
    tr=[]
    for coin,ws in data["trades"].items():
        for w,t in ws.items():
            if len(t): tt=t.copy(); tt["coin"]=coin; tr.append(tt)
    T=pd.concat(tr)
    out["trades"]=T.groupby("coin").net_profit_loss_percent.agg(["size","mean","median","sum"])
    out["trades share positive"]=float((T.net_profit_loss_percent>0).mean())
    return out
