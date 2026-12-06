def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allret = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            r1 = np.full(n, np.nan); r1[1:] = c[1:]/c[:-1]-1
            r3 = np.full(n, np.nan); r3[3:] = c[3:]/c[:-3]-1
            r5 = np.full(n, np.nan); r5[5:] = c[5:]/c[:-5]-1
            # rolling 60-day std of r1 for standardisation
            s = pd.Series(r1).rolling(60, min_periods=20).std().values
            for h in [1,2,3,5,10]:
                f = np.full(n, np.nan); f[:n-h] = c[h:]/c[:n-h]-1
                allret.setdefault((coin,h), []).extend(list(f[::h][~np.isnan(f[::h])]))
                for i in range(0, n, h):
                    rows.append(dict(coin=coin, w=w, i=i, h=h, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     r1=r1[i], r3=r3[i], r5=r5[i], z=r1[i]/s[i] if s[i] and not np.isnan(s[i]) else np.nan,
                                     fwd=f[i]))
    df = pd.DataFrame(rows).dropna(subset=["fwd","r1"])
    drift = {k: np.mean(v) for k,v in allret.items()}
    df["ex"] = df["fwd"] - df.apply(lambda r: drift[(r.coin,r.h)], axis=1)
    fa = df[(df.trend=="falling")&(df.ag=="agitated")]
    out = {}
    def t1(x):
        x = x.dropna(); 
        return pd.Series({"n":len(x),"mean_%":x.mean()*100,"t":x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    # By horizon: down days in FA, excess fwd, and correlation with fall
    res=[]
    for h,g in fa.groupby("h"):
        d=g[g.r1<0]
        rr=stats.spearmanr(-d.r1, d.ex)
        res.append(dict(h=h, n_down=len(d), ex_down_pct=d.ex.mean()*100,
                        t_down=d.ex.mean()/(d.ex.std()/np.sqrt(len(d))),
                        ex_up_pct=g[g.r1>0].ex.mean()*100, spearman_fall_vs_ex=rr[0], sp_p=rr[1]))
    out["FA by horizon (down days)"]=pd.DataFrame(res)
    # Buckets of z on h=1 and h=3 in FA
    for h in [1,3,5]:
        g=fa[fa.h==h].copy()
        g["zb"]=pd.cut(g.z,[-99,-2,-1,-0.5,0,0.5,1,99])
        out[f"FA h{h} by z bucket"]=g.groupby("zb").ex.apply(t1).unstack()
    # 3-day and 5-day fall
    for h in [1,3,5]:
        g=fa[fa.h==h].copy()
        g["b3"]=pd.qcut(g.r3,5,duplicates="drop")
        out[f"FA h{h} by r3 quintile"]=g.groupby("b3").ex.apply(t1).unstack()
    # by coin and year, h=1 down days, z<-1
    g=fa[(fa.h==1)&(fa.z<-1)]
    out["FA h1 z<-1 by coin"]=g.groupby("coin").ex.apply(t1).unstack()
    out["FA h1 z<-1 by year"]=g.groupby("year").ex.apply(t1).unstack()
    g=fa[(fa.h==3)&(fa.z<-1)]
    out["FA h3 z<-1 by coin"]=g.groupby("coin").ex.apply(t1).unstack()
    # other regimes for comparison h=1 z<-1
    g=df[(df.h==1)&(df.z<-1)]
    out["all regimes h1 z<-1"]=g.groupby(["trend","ag"]).ex.apply(t1).unstack()
    g=df[(df.h==3)&(df.z<-1)]
    out["all regimes h3 z<-1"]=g.groupby(["trend","ag"]).ex.apply(t1).unstack()
    return out
