def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; h=b["high"]; l=b["low"]
            r1=c.pct_change(); sd20=r1.rolling(20).std()
            fa=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")).astype(int)
            grp=(fa!=fa.shift()).cumsum()
            age=fa.groupby(grp).cumsum()
            up=(r1>0).astype(int); ugrp=(up!=up.shift()).cumsum(); upstreak=up.groupby(ugrp).cumsum()
            df=pd.DataFrame({"coin":coin,"fa":fa.astype(bool),"age":age,
                "r20z":(c/c.shift(20)-1)/(sd20*np.sqrt(20)),
                "r5z":(c/c.shift(5)-1)/(sd20*np.sqrt(5)),
                "ma5gap":(c/c.rolling(5).mean()-1)/sd20,
                "dist20lo":(c/l.rolling(20).min()-1)/sd20,
                "upstreak":upstreak,
                "volchg":r1.rolling(5).std()/sd20,
                "pos":np.arange(len(b)),
                "f1":c.shift(-1)/c-1,"f5":c.shift(-5)/c-1,"f10":c.shift(-10)/c-1,
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D")})
            rows.append(df)
    D=pd.concat(rows,ignore_index=True)
    drift={k:D[f"f{k}"].mean() for k in (1,5,10)}
    F=D[D.fa]
    out={}
    tot=[]
    for k in (1,5,10):
        G=F[F.pos%k==0].dropna(subset=[f"f{k}"]); x=G[f"f{k}"]-drift[k]
        dd=G.assign(x=x).groupby("day").x.sum()
        tot.append((k,len(x),len(dd),round(x.mean()*100,3),round(x.mean()/(dd.std()*np.sqrt(len(dd))/len(x)),2)))
    out["fa_overall"]=pd.DataFrame(tot,columns=["h","n","days","excess_pct","t_day"])
    res=[]
    for feat in ["age","r20z","r5z","ma5gap","dist20lo","upstreak","volchg"]:
        for k in (1,5,10):
            G=F[F.pos%k==0].dropna(subset=[feat,f"f{k}"]).copy()
            try: G["q"]=pd.qcut(G[feat].rank(method="first"),3,labels=False)
            except: continue
            for q,g in G.groupby("q"):
                x=g[f"f{k}"]-drift[k]; dd=g.assign(x=x).groupby("day").x.sum()
                t=x.mean()/(dd.std()*np.sqrt(len(dd))/len(x)) if len(dd)>2 else np.nan
                res.append((feat,k,q,round(g[feat].mean(),2),len(g),round(x.mean()*100,3),round(t,2)))
    R=pd.DataFrame(res,columns=["feat","h","q","fmean","n","excess_pct","t_day"])
    out["terciles_a"]=R.iloc[:33]; out["terciles_b"]=R.iloc[33:]
    return out
