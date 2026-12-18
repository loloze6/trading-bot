def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            sd=r1.rolling(20).std()
            z=r1/sd
            fwd5=c.shift(-5)/c-1
            r5p=c/c.shift(5)-1
            r20p=c/c.shift(20)-1
            hi20=c.rolling(20).max(); lo20=c.rolling(20).min()
            pos=(c-lo20)/(hi20-lo20)
            z5=r5p/(sd*np.sqrt(5)); z20=r20p/(sd*np.sqrt(20))
            for i in range(0,len(b),5):
                if i+5>=len(b): break
                rows.append(dict(coin=coin,w=w,day=pd.Timestamp(b["timestamp"].iloc[i]).floor("D"),
                    z=z.iloc[i],fwd5=fwd5.iloc[i],z5=z5.iloc[i],z20=z20.iloc[i],pos=pos.iloc[i],
                    trend=b["regime_trend"].iloc[i],agit=b["regime_agitation"].iloc[i]))
    d=pd.DataFrame(rows).dropna(subset=["z","fwd5","z5","z20"])
    d["ex"]=d["fwd5"]-d.groupby("coin")["fwd5"].transform("mean")
    d["reg"]=d["trend"]+"_"+d["agit"]
    out={}
    def corrs(g):
        res={}
        for v in ["z","z5","z20","pos"]:
            gg=g.dropna(subset=[v])
            if len(gg)>20:
                r,p=stats.spearmanr(gg[v],gg["ex"]); res[v+"_rho"]=round(r,3); res[v+"_p"]=round(p,4)
        res["n"]=len(g); return pd.Series(res)
    out["spearman by regime"]=d.groupby("reg").apply(corrs)
    out["spearman by trend"]=d.groupby("trend").apply(corrs)
    out["spearman by agit"]=d.groupby("agit").apply(corrs)
    out["spearman all"]=corrs(d).to_frame().T
    # terciles of z5 within rising and within agitated
    def terc(g,v):
        g=g.copy(); g["q"]=pd.qcut(g[v].rank(method="first"),3,labels=["lo","mid","hi"])
        s=g.groupby("q")["ex"].agg(["size","mean"])
        lo=g[g.q=="lo"]["ex"]; hi=g[g.q=="hi"]["ex"]
        t=stats.ttest_ind(hi,lo,equal_var=False).statistic
        s["t_hi_lo"]=t; return s
    for reg in ["rising_agitated","rising_calm","choppy_agitated","falling_calm","falling_agitated","choppy_calm"]:
        g=d[d.reg==reg]
        if len(g)>60:
            out["z20 terciles "+reg]=terc(g,"z20")
    # signed z in rising (any agit) split by sign
    ri=d[d.trend=="rising"]
    out["rising: z terciles"]=terc(ri,"z")
    # by window, correlation z20 vs ex in choppy+agitated
    ca=d[d.agit=="agitated"]
    wc={}
    for w,g in ca.groupby("w"):
        if len(g)>15: wc[w]=(len(g),round(stats.spearmanr(g["z20"],g["ex"])[0],3))
    out["agitated z20 rho by window"]=pd.DataFrame(wc,index=["n","rho"]).T
    wc={}
    for w,g in ri.groupby("w"):
        if len(g)>15: wc[w]=(len(g),round(stats.spearmanr(g["z"],g["ex"])[0],3))
    out["rising z rho by window"]=pd.DataFrame(wc,index=["n","rho"]).T
    return out
