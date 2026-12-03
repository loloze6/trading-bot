def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    allrets={}
    for coin,ws in data["bars"].items():
        r=[]
        for w,b in ws.items():
            c=b["close"].values
            for i in range(0,len(c)-H,H):
                r.append(c[i+H]/c[i]-1)
        allrets[coin]=np.mean(r) if r else np.nan
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]; v=b["volume"]
            lr=np.log(c).diff()
            f=pd.DataFrame({
              "depth30": c/c.rolling(30,min_periods=30).max()-1,
              "up30": c/c.rolling(30,min_periods=30).min()-1,
              "ret1": c.pct_change(1),"ret3":c.pct_change(3),"ret5": c.pct_change(5),"ret10": c.pct_change(10),"ret20":c.pct_change(20),
              "clv": ((c-l)/(h-l)).where(h>l),
              "width": ((h-l)/c)/((h-l)/c).rolling(20,min_periods=20).mean(),
              "vol10_20": lr.rolling(10).std()/lr.rolling(60,min_periods=40).std(),
              "volr": v/v.rolling(20,min_periods=20).mean(),
              "pos20": (c-l.rolling(20).min())/(h.rolling(20).max()-l.rolling(20).min()),
              "ma20dist": c/c.rolling(20).mean()-1,
              "downdays5": (lr<0).astype(float).rolling(5).sum(),
            })
            f["fwd"]=c.shift(-H)/c-1
            f["exc"]=f["fwd"]-allrets[coin]
            f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            f["reg"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            f["coin"]=coin; f["w"]=w
            f=f.iloc[::H]
            rows.append(f[f["reg"]&f["fwd"].notna()])
    d=pd.concat(rows)
    out={"n cases":len(d),"coins":d.coin.value_counts(),"mean exc":d.exc.mean(),"mean fwd":d.fwd.mean()}
    feats=["depth30","up30","ret1","ret3","ret5","ret10","ret20","clv","width","vol10_20","volr","pos20","ma20dist","downdays5"]
    res=[]
    for ft in feats:
        x=d[[ft,"exc","day"]].dropna()
        if len(x)<30: continue
        z=(x[ft]-x[ft].mean())/x[ft].std()
        slope=np.sum(z*(x.exc-x.exc.mean()))/np.sum(z*z)
        e=(x.exc-x.exc.mean())-slope*z
        g=(z*e).groupby(x.day).sum()
        se=np.sqrt(np.sum(g**2))/np.sum(z*z)
        q=pd.qcut(x[ft],3,labels=False,duplicates="drop")
        m=x.exc.groupby(q).mean()
        res.append({"feat":ft,"n":len(x),"slope_per_sd":slope,"t_cl":slope/se,"rho":stats.spearmanr(x[ft],x.exc)[0],"low3":m.iloc[0],"mid3":m.iloc[1] if len(m)>2 else np.nan,"high3":m.iloc[-1]})
    out["features"]=pd.DataFrame(res).round(4)
    out["by weekday"]=d.groupby("wd").exc.agg(["count","mean"]).round(4)
    out["by window"]=d.groupby("w").exc.agg(["count","mean"]).round(4)
    out["by coin"]=d.groupby("coin").exc.agg(["count","mean"]).round(4)
    # book: around largest gains/losses
    bk=[]
    for coin,ws in data["days"].items():
        for w,dd in ws.items():
            bb=data["bars"][coin][w]
            x=dd.copy(); x["alloc"]=bb["postRebalance_current_allocation"].values[:len(x)] if len(bb)==len(x) else np.nan
            x["coin"]=coin
            bk.append(x)
    bk=pd.concat(bk)
    bk=bk[bk.book_return.notna()]
    bk["inpos"]=bk.alloc.shift(1).abs()>0
    out["book mean ret in pos / sd"]=pd.Series({"mean":bk[bk.inpos].book_return.mean(),"sd":bk[bk.inpos].book_return.std(),"n":bk.inpos.sum()})
    return out
