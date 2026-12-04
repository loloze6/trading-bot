def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    # --- book contributions on regime days
    rows = []
    for coin, ws in bars.items():
        allret = []
        for w, b in ws.items():
            c = b["close"].values
            r = np.r_[c[1:]/c[:-1]-1, np.nan]
            allret.append(r[:-1])
        mu = np.nanmean(np.concatenate(allret)) if allret else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            nxt = np.r_[c[1:]/c[:-1]-1, np.nan]
            pos = b["postRebalance_current_allocation"].fillna(0).values
            reg = (b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            for i in range(len(b)-1):
                if reg.iloc[i]:
                    rows.append(dict(coin=coin, w=w, yr=yr[i], pos=pos[i], ret=nxt[i],
                                     gain=pos[i]*nxt[i], drift=pos[i]*mu))
    df = pd.DataFrame(rows)
    out["regime coin-days by coin"] = df.groupby("coin").agg(n=("ret","size"), inpos=("pos", lambda x:(x.abs()>0).mean()),
        gain_sum=("gain","sum"), drift_sum=("drift","sum"), mean_ret=("ret","mean"))
    out["gain by year"] = df.groupby("yr").agg(n=("ret","size"), gain_sum=("gain","sum"), drift_sum=("drift","sum"))
    out["gain by window"] = df.groupby("w").agg(n=("ret","size"), gain_sum=("gain","sum"), drift_sum=("drift","sum"))
    out["total gain, drift part"] = pd.Series({"gain": df.gain.sum(), "drift": df.drift.sum()})
    # top contributions concentration
    g = df[df.pos.abs()>0].gain.sort_values(ascending=False)
    out["gain share top 10 coin-days"] = float(g.head(10).sum()/g.sum()) if g.sum()!=0 else np.nan
    # --- signal analysis from prices on choppy calm bars
    rec = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c=b["close"]; rng=(b["high"]-b["low"]).abs()
            ratio = rng.rolling(3).mean()/rng.rolling(20).mean()-1
            r20 = c/c.shift(20)-1
            dayret = c/b["open"]-1
            reg = (b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            for h in [1,3,5,10]:
                fwd = c.shift(-h)/c-1
                for i in range(0,len(b),h):
                    if reg.iloc[i] and not np.isnan(ratio.iloc[i]) and not np.isnan(fwd.iloc[i]):
                        rec.append(dict(coin=coin,h=h,ratio=ratio.iloc[i],r20=r20.iloc[i],
                                        dr=dayret.iloc[i],fwd=fwd.iloc[i]))
    s = pd.DataFrame(rec)
    res=[]
    for h,gg in s.groupby("h"):
        gg=gg.copy(); gg["ex"]=gg.fwd-gg.groupby("coin").fwd.transform("mean")
        for name,sub in [("all",gg),("r20>0",gg[gg.r20>0]),("r20<=0",gg[gg.r20<=0]),
                         ("day up",gg[gg.dr>0]),("day down",gg[gg.dr<=0])]:
            sub=sub.dropna(subset=["ratio","ex"])
            if len(sub)>10:
                lr=stats.linregress(sub.ratio,sub.ex)
                res.append(dict(h=h,grp=name,n=len(sub),slope=lr.slope,t=lr.slope/lr.stderr,mean_fwd=sub.fwd.mean()))
    out["slope ratio->excess fwd"]=pd.DataFrame(res)
    s3=s[s.h==3].copy()
    s3["rq"]=pd.qcut(s3.ratio,3,labels=False)
    s3["pos20"]=s3.r20>0
    out["h3 fwd by ratio tercile x r20>0"]=s3.groupby(["pos20","rq"]).fwd.agg(["size","mean"])
    s3["r20q"]=pd.qcut(s3.r20,4,labels=False)
    out["h3 fwd by r20 quartile"]=s3.groupby("r20q").agg(n=("fwd","size"),fwd=("fwd","mean"),r20=("r20","mean"))
    return out
