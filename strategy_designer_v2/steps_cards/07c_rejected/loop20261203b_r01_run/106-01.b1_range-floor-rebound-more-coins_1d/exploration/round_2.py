def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); hi=b["high"].astype(float).rolling(20).max(); lo=b["low"].astype(float).rolling(20).min()
            pos=(c-lo)/(hi-lo)
            r1=c.pct_change()
            vol=r1.rolling(20).std()
            z=r1/vol
            reg=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            day=pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in [1,2,3,5,10]:
                fr=c.shift(-h)/c-1
                for i in range(0,len(b),h):
                    if pd.isna(fr.iloc[i]): continue
                    rows.append(dict(coin=coin,w=w,h=h,fr=fr.iloc[i],pos=pos.iloc[i],r1=r1.iloc[i],z=z.iloc[i],reg=bool(reg.iloc[i]),day=day.iloc[i],year=day.iloc[i].year))
    df=pd.DataFrame(rows)
    df["drift"]=df.groupby(["coin","h"])["fr"].transform("mean")
    df["ex"]=df["fr"]-df["drift"]
    out={}
    d=df[df.reg & df.z.notna() & df.pos.notna()].copy()
    dn=d[d.r1<0].copy()
    dn["fall"]=-dn.z
    def clus_slope(g,x):
        X=g[x].values; y=g.ex.values; Xc=X-X.mean(); b=(Xc*(y-y.mean())).sum()/(Xc**2).sum()
        a=y.mean()-b*X.mean(); e=y-a-b*X
        s=pd.Series(Xc*e).groupby(g.day.values).sum()
        se=np.sqrt((s**2).sum())/(Xc**2).sum()
        return b,b/se,g.day.nunique()
    t=[]
    for h in [1,2,3,5,10]:
        g=dn[dn.h==h]
        for x in ["fall","pos"]:
            b,tt,nd=clus_slope(g,x); t.append(dict(h=h,x=x,n=len(g),days=nd,slope=b,t=tt))
        g2=g.copy(); g2["depth"]=g2.fall*(1-g2.pos)
        b,tt,nd=clus_slope(g2,"depth"); t.append(dict(h=h,x="fall*(1-pos)",n=len(g2),days=nd,slope=b,t=tt))
    out["slopes_down"]=pd.DataFrame(t)
    t=[]
    for h in [1,3,5]:
        g=dn[dn.h==h].copy()
        g["fq"]=pd.qcut(g.fall,3,labels=["small","med","big"])
        for q,gg in g.groupby("fq",observed=True):
            s=gg.groupby("day")["ex"].sum()
            t.append(dict(h=h,fall=q,n=len(gg),fall_z=gg.fall.mean(),ex=gg.ex.mean(),tot=gg.fr.mean(),t=s.mean()/(s.std(ddof=1)/np.sqrt(len(s)))))
    out["fall_terciles"]=pd.DataFrame(t)
    g=dn[dn.h==3].copy(); g["fq"]=pd.qcut(g.fall,2,labels=["smaller","bigger"])
    out["h3_coin_fall"]=g.groupby(["coin","fq"],observed=True)["ex"].agg(["count","mean"]).unstack()
    out["h3_year_fall"]=g.groupby(["year","fq"],observed=True)["ex"].agg(["count","mean"]).unstack()
    g=dn[dn.h==1].copy(); g["fq"]=pd.qcut(g.fall,2,labels=["smaller","bigger"])
    out["h1_coin_fall"]=g.groupby(["coin","fq"],observed=True)["ex"].agg(["count","mean"]).unstack()
    out["coin_usual_3d"]=df[df.h==3].groupby("coin")["fr"].agg(["mean","std"])
    return out
