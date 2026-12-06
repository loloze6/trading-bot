def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r=c.pct_change()
            b["s20"]=r.rolling(20).std()
            for L in (10,20,40,60):
                hi=b["high"].rolling(L).max(); lo=b["low"].rolling(L).min()
                b[f"rpos{L}"]=(c-lo)/(hi-lo)
            lo20=b["low"].rolling(20).min()
            b["lowdist"]=(c/lo20-1)/b["s20"]
            b["r20"]=c/c.shift(20)-1
            for h in (5,10):
                b[f"f{h}"]=c.shift(-h)/c-1
            b["coin"]=coin; b["win"]=w; b["pos"]=np.arange(len(b))
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            b["cc"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    for h in (5,10):
        g=d[d.pos%h==0]
        d[f"x{h}"]=d[f"f{h}"]-d.coin.map(g.groupby("coin")[f"f{h}"].mean())
    cc=d[d.cc]; out={}
    res=[]
    for h in (5,10):
        g=cc[cc.pos%h==0]
        for f in ["rpos10","rpos20","rpos40","rpos60","lowdist","r20"]:
            s=g[[f,f"x{h}","day","coin","win"]].dropna()
            sl,ic,rr,p,se=stats.linregress(s[f],s[f"x{h}"])
            # day-clustered: regress on per-day mean
            dm=s.groupby("day")[[f,f"x{h}"]].mean()
            sl2,_,_,_,se2=stats.linregress(dm[f],dm[f"x{h}"])
            q=s[f].rank(pct=True)
            res.append([h,f,len(s),len(dm),round(sl/se,2),round(sl2/se2,2),
                        round(s.loc[q<=1/3,f"x{h}"].mean()*100,2),round(s.loc[(q>1/3)&(q<=2/3),f"x{h}"].mean()*100,2),round(s.loc[q>2/3,f"x{h}"].mean()*100,2)])
    out["cc range pos"]=pd.DataFrame(res,columns=["h","feat","n","days","t","t_daymean","low3%","mid3%","high3%"])
    g=cc[cc.pos%5==0].dropna(subset=["rpos20","x5"])
    out["rpos20 by coin"]=g.groupby("coin").apply(lambda s: pd.Series({"n":len(s),"corr":s.rpos20.corr(s.x5),"low_half_x5%":s.loc[s.rpos20<0.5,"x5"].mean()*100,"high_half_x5%":s.loc[s.rpos20>=0.5,"x5"].mean()*100}))
    g=g.assign(half=np.where(g.yr<=2019,"<=2019",">=2020"))
    out["rpos20 by era"]=g.groupby("half").apply(lambda s: pd.Series({"n":len(s),"corr":s.rpos20.corr(s.x5),"low_half_x5%":s.loc[s.rpos20<0.5,"x5"].mean()*100,"high_half_x5%":s.loc[s.rpos20>=0.5,"x5"].mean()*100}))
    # short-side only: total forward return graded by (1-rpos20)
    g2=cc[cc.pos%10==0].dropna(subset=["rpos20","f10"])
    out["cc f10 total by rpos20 quintile"]=g2.assign(b=pd.qcut(g2.rpos20,4,labels=False)).groupby("b")[["rpos20","f10","x10"]].agg(["count","mean"])
    # unconditional cc excess per coin
    g=cc[cc.pos%10==0].dropna(subset=["x10"])
    out["cc x10 by coin"]=g.groupby("coin")["x10"].agg(["count","mean"])
    out["cc x10 t all"]=float(stats.ttest_1samp(g.x10,0).statistic)
    return out
