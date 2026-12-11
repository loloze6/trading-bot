def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; v=b["volume"]
            f={}
            f["vr7"]=np.log(v.rolling(7).mean()/v.shift(7).rolling(30).mean())
            f["vr1"]=np.log(v/v.shift(1).rolling(30).mean())
            f["r1"]=c.pct_change()
            f["r3"]=c.pct_change(3)
            f["r7"]=c.pct_change(7)
            f["r20"]=c.pct_change(20)
            f["dhi20"]=c/b["high"].rolling(20).max()-1
            rng=(b["high"]-b["low"])
            f["clv"]=(c-b["low"])/rng.replace(0,np.nan)
            f["rng_rel"]=np.log(rng/c/ (rng/c).shift(1).rolling(20).mean())
            f["vol20"]=c.pct_change().rolling(20).std()
            f["upday7"]=(c.diff()>0).astype(float).rolling(7).sum()
            d=pd.DataFrame(f)
            d["coin"]=coin; d["w"]=w
            d["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            d["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            d["year"]=pd.to_datetime(b["timestamp"]).dt.year
            d["rc"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            d["pos"]=b["postRebalance_current_allocation"]
            d["fc"]=b["forecast"]
            for h in (2,5):
                d[f"f{h}"]=c.shift(-h)/c-1
                d[f"g{h}"]=(np.arange(len(b))%h==0)
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    out={}
    for h in (2,5):
        G=D[D[f"g{h}"]&D[f"f{h}"].notna()].copy()
        drift=G.groupby("coin")[f"f{h}"].mean()
        G["ex"]=G[f"f{h}"]-G["coin"].map(drift)
        R=G[G["rc"]].copy()
        out[f"h{h} rc n, mean ex, mean raw"]=f"{len(R)} {R['ex'].mean():.4f} {R[f'f{h}'].mean():.4f}"
        res=[]
        for feat in ["vr7","vr1","r1","r3","r7","r20","dhi20","clv","rng_rel","vol20","upday7"]:
            X=R[[feat,"ex","day"]].dropna()
            if len(X)<50: continue
            q=pd.qcut(X[feat].rank(method="first"),5,labels=False)
            m=X.groupby(q)["ex"].mean()
            rho,p=stats.spearmanr(X[feat],X["ex"])
            top=X[q==4]["ex"]; bot=X[q==0]["ex"]
            t=stats.ttest_ind(top,bot,equal_var=False).statistic
            res.append([feat,len(X),*[round(x*100,2) for x in m.values],round(rho,3),round(t,2)])
        out[f"h{h} quintile ex% (q0..q4), spearman, t q4-q0"]=pd.DataFrame(res,columns=["feat","n","q0","q1","q2","q3","q4","rho","t"])
        if h==2:
            out["h2 rc by weekday"]=R.groupby("wd")["ex"].agg(["count","mean"])
            out["h2 rc by year"]=R.groupby("year")["ex"].agg(["count","mean"])
            out["h2 rc by coin"]=R.groupby("coin")["ex"].agg(["count","mean"])
    return out
