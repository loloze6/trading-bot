def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r1=c.pct_change()
            sd30=r1.rolling(30,min_periods=20).std()
            f=pd.DataFrame({
                "coin":coin,"win":w,
                "ts":pd.to_datetime(b["timestamp"]),
                "ra":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated"),
                "s1":r1/sd30,
                "s3":(c/c.shift(3)-1)/(sd30*np.sqrt(3)),
                "s10":(c/c.shift(10)-1)/(sd30*np.sqrt(10)),
                "s20":(c/c.shift(20)-1)/(sd30*np.sqrt(20)),
                "hi20":(c/c.rolling(20).max()-1)/sd30,
                "clv":(c-b["low"])/(b["high"]-b["low"]).replace(0,np.nan),
                "rng":((b["high"]-b["low"])/c)/sd30,
                "volratio":r1.rolling(10).std()/r1.rolling(60).std(),
                "vol30":sd30,
                "fwd3":c.shift(-3)/c-1,
                "fwd5":c.shift(-5)/c-1,
                "pos":np.arange(len(b)),
            })
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    out={}
    out["n bars, share RA"]=pd.Series({"bars":len(d),"RA":int(d.ra.sum())})
    for h in [3,5]:
        g=d[(d.pos%h==0)&d.ra].copy()
        drift=d[d.pos%h==0].groupby("coin")[f"fwd{h}"].mean()
        g["ex"]=g[f"fwd{h}"]-g.coin.map(drift)
        g=g.dropna(subset=["ex"])
        res={}
        for feat in ["s1","s3","s10","s20","hi20","clv","rng","volratio","vol30"]:
            gg=g.dropna(subset=[feat])
            q=pd.qcut(gg[feat].rank(method="first"),5,labels=False)
            t=gg.groupby(q)["ex"].agg(["mean","count"])
            rho,p=stats.spearmanr(gg[feat],gg["ex"])
            res[feat]=list(np.round(t["mean"].values*100,2))+[int(len(gg)),round(rho,3),round(p,3)]
        out[f"h{h} excess % by quintile q1..q5, n, rho, p"]=pd.DataFrame(res,index=["q1","q2","q3","q4","q5","n","rho","p"]).T
        if h==3:
            g["wd"]=g.ts.dt.weekday
            out["h3 ex by weekday"]=g.groupby("wd")["ex"].agg(["mean","count"])
            out["h3 ex by window"]=g.groupby("win")["ex"].agg(["mean","count"])
    # book on RA days
    dd=[]
    for coin,wins in data["days"].items():
        for w,x in wins.items():
            x=x.copy(); x["coin"]=coin; x["win"]=w
            bb=data["bars"][coin][w].copy()
            bb["day"]=pd.to_datetime(bb["timestamp"]).dt.floor("D")
            last=bb.groupby("day").last()
            x["day"]=pd.to_datetime(x["day"])
            x=x.merge(last[["regime_trend","regime_agitation","postRebalance_current_allocation"]],left_on="day",right_index=True,how="left")
            x["prevRA"]=((x.regime_trend=="rising")&(x.regime_agitation=="agitated")).shift(1)
            x["wd"]=x.day.dt.weekday
            dd.append(x)
    D=pd.concat(dd)
    R=D[D.prevRA==True]
    out["book ret RA days by weekday bps"]=(R.groupby("wd")[["book_return","coin_return"]].mean()*1e4).round(1)
    return out
