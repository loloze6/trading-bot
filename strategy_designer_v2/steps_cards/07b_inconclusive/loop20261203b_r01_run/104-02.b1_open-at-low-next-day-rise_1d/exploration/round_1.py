def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        # coin mean daily return over all windows
        allr=[]
        for w,b in ws.items():
            c=b["close"].values
            allr.append(c[1:]/c[:-1]-1)
        mu=np.nanmean(np.concatenate(allr)) if allr else 0
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            o,h,l,c=[b[k].astype(float).values for k in ["open","high","low","close"]]
            n=len(b)
            for i in range(1,n):
                rng=h[i]-l[i]
                if rng<=0: continue
                reg=(b["regime_trend"].iloc[i]=="choppy") and (b["regime_agitation"].iloc[i]=="agitated")
                d={"coin":coin,"win":w,"pos":i,"day":str(b["timestamp"].iloc[i])[:10],
                   "reg":reg,"up":c[i]>c[i-1],"share":(o[i]-l[i])/rng,"cl":(c[i]-l[i])/rng,
                   "year":str(b["timestamp"].iloc[i])[:4]}
                for H in (1,3,5):
                    d[f"r{H}"]=(c[i+H]/c[i]-1-H*mu) if i+H<n else np.nan
                    d[f"t{H}"]=(c[i+H]/c[i]-1) if i+H<n else np.nan
                rows.append(d)
    df=pd.DataFrame(rows)
    def clt(sub,y,xs):
        sub=sub.dropna(subset=[y]+xs)
        X=np.column_stack([np.ones(len(sub))]+[sub[x].values for x in xs]); Y=sub[y].values
        XtX=np.linalg.inv(X.T@X); bta=XtX@X.T@Y; e=Y-X@bta
        S=np.zeros((X.shape[1],)*2)
        for _,g in pd.DataFrame(X*e[:,None]).groupby(sub["day"].values):
            s=g.sum().values; S+=np.outer(s,s)
        se=np.sqrt(np.diag(XtX@S@XtX))
        return {f"b_{k}":v for k,v in zip(["c"]+xs,bta)} | {f"t_{k}":v for k,v in zip(["c"]+xs,bta/se)} | {"n":len(sub)}
    out={}
    R=df[df.reg]
    tab=[]
    for lab,sub in [("up",R[R.up]),("down",R[~R.up])]:
        for H in (1,3,5):
            s=sub[sub.pos%H==0]
            tab.append(pd.Series(clt(s,f"r{H}",["share"]),name=f"{lab}_h{H}"))
            tab.append(pd.Series(clt(s,f"r{H}",["share","cl"]),name=f"{lab}_h{H}_+cl"))
    out["regs"]=pd.DataFrame(tab).round(4)
    U=R[R.up].copy(); U["q"]=pd.qcut(U.share,5,labels=False)
    out["quint_up"]=U.groupby("q").agg(n=("r1","size"),r1=("r1","mean"),t1=("t1","mean"),r3=("r3","mean"),r5=("r5","mean"),cl=("cl","mean")).round(4)
    U["low"]=U.share<U.share.quantile(0.2)
    out["by_coin"]=U.groupby(["coin","low"]).r1.agg(["size","mean"]).unstack().round(4)
    out["by_year"]=U.groupby(["year","low"]).r1.agg(["size","mean"]).unstack().round(4)
    out["all_up_vs_down_r1"]=R.groupby("up").r1.agg(["size","mean"]).round(4)
    return out
