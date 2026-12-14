def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
            r1=c.pct_change()
            sd20=r1.rolling(20).std()
            df=pd.DataFrame({
                "coin":coin,"win":w,
                "fa":(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated"),
                "trend":b["regime_trend"],"agit":b["regime_agitation"],
                "cl":(c-l)/(h-l).replace(0,np.nan),
                "rng":(h-l)/c/sd20,
                "r1z":r1/sd20,
                "r3z":(c/c.shift(3)-1)/(sd20*np.sqrt(3)),
                "r10z":(c/c.shift(10)-1)/(sd20*np.sqrt(10)),
                "dist20hi":(c/h.rolling(20).max()-1)/sd20,
                "dist20lo":(c/l.rolling(20).min()-1)/sd20,
                "body":(c-o)/(h-l).replace(0,np.nan),
                "volr":b["volume"]/b["volume"].rolling(20).mean(),
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "pos":np.arange(len(b)),
                "f1":c.shift(-1)/c-1,"f3":c.shift(-3)/c-1,"f5":c.shift(-5)/c-1,
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D")})
            rows.append(df)
    D=pd.concat(rows,ignore_index=True)
    drift={k:D[f"f{k}"].mean() for k in (1,3,5)}
    out={}
    F=D[D.fa].copy()
    out["n_fa_bars"]=len(F)
    out["n_fa_days"]=F.day.nunique()
    res=[]
    for feat in ["cl","rng","r1z","r3z","r10z","dist20hi","dist20lo","body","volr"]:
        for k in (1,3,5):
            G=F[(F.pos%k==0)].dropna(subset=[feat,f"f{k}"])
            try: G["q"]=pd.qcut(G[feat],5,labels=False,duplicates="drop")
            except: continue
            for q,g in G.groupby("q"):
                x=g[f"f{k}"]-drift[k]
                dd=g.assign(x=x).groupby("day").x.sum()
                t=x.mean()/ (dd.std(ddof=1)*np.sqrt(len(dd))/len(x)) if len(dd)>2 else np.nan
                res.append((feat,k,q,round(g[feat].mean(),2),len(g),round(x.mean()*100,3),round(t,2)))
    R=pd.DataFrame(res,columns=["feat","h","q","fmean","n","excess_pct","t_day"])
    out["quintiles_a"]=R[R.feat.isin(["cl","rng","r1z"])]
    out["quintiles_b"]=R[R.feat.isin(["r3z","r10z","dist20hi"])]
    out["quintiles_c"]=R[R.feat.isin(["dist20lo","body","volr"])]
    wd=[]
    for d_,g in F.groupby("wd"):
        x=(g.f1-drift[1]).dropna(); wd.append((d_,len(x),round(x.mean()*100,3),round(stats.ttest_1samp(x,0).statistic,2)))
    out["weekday_fa"]=pd.DataFrame(wd,columns=["wd","n","excess_pct","t"])
    reg=[]
    for (tr,ag),g in D.groupby(["trend","agit"]):
        x=(g.f1-drift[1]).dropna(); reg.append((tr,ag,len(x),round(x.mean()*100,3)))
    out["regimes_f1"]=pd.DataFrame(reg,columns=["trend","agit","n","excess_pct"])
    out["fa_by_coin"]=F.groupby("coin").apply(lambda g: pd.Series({"n":len(g),"f1ex":(g.f1-drift[1]).mean()*100,"f5ex":(g[g.pos%5==0].f5-drift[5]).mean()*100}))
    return out
