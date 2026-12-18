def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    dl=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            sd=r1.rolling(20).std()
            z=r1/sd
            fwd5=c.shift(-5)/c-1
            fwd1=c.shift(-1)/c-1
            ts=pd.to_datetime(b["timestamp"])
            for i in range(len(b)):
                dl.append((coin,w,ts.iloc[i].weekday(),fwd1.iloc[i],z.iloc[i],b["regime_agitation"].iloc[i],b["regime_trend"].iloc[i]))
            for i in range(0,len(b),5):
                if i+5>=len(b): break
                rows.append(dict(coin=coin,w=w,day=ts.iloc[i].floor("D"),z=z.iloc[i],fwd5=fwd5.iloc[i],
                    trend=b["regime_trend"].iloc[i],agit=b["regime_agitation"].iloc[i]))
    d=pd.DataFrame(rows).dropna(subset=["z","fwd5"])
    d["ex"]=d["fwd5"]-d.groupby("coin")["fwd5"].transform("mean")
    out={}
    def dayt(g):
        s=g.groupby("day")["ex"].sum(); n=len(s)
        return s.sum()/len(g), (s.mean()/(s.std()/np.sqrt(n)) if n>2 else np.nan), n
    def terc(g,v,name):
        g=g.copy(); g["q"]=pd.qcut(g[v].rank(method="first"),3,labels=["lo","mid","hi"])
        s=g.groupby("q")["ex"].agg(["size","mean"])
        t=stats.ttest_ind(g[g.q=="hi"]["ex"],g[g.q=="lo"]["ex"],equal_var=False).statistic
        s["t_hi_lo"]=t; out[name]=s
    calm=d[d.agit=="calm"]
    terc(calm,"z","calm: signed z terciles")
    terc(d,"z","all: signed z terciles")
    # signed-direction ex: ex*sign(z), graded
    d["sex"]=d["ex"]*np.sign(d["z"])
    cs=d[d.agit=="calm"].copy(); cs["ex"]=cs["sex"]
    cs["za"]=cs["z"].abs()
    terc(cs,"za","calm: |z| terciles, move in day's direction")
    m,t,n=dayt(cs); out["calm signed-direction ex, day t"]=pd.Series(dict(mean=m,t=t,days=n,cases=len(cs)))
    wc={}
    for w,g in calm.groupby("w"):
        if len(g)>12: wc[w]=(len(g),round(stats.spearmanr(g["z"],g["ex"])[0],3))
    out["calm z rho by window"]=pd.DataFrame(wc,index=["n","rho"]).T
    # up vs down side, all regimes
    up=d[d.z>0].copy(); dn=d[d.z<0].copy()
    for nm,g in [("up days",up),("down days",dn)]:
        r,p=stats.spearmanr(g["z"].abs(),g["ex"]); out[nm+": |z| vs ex"]=pd.Series(dict(n=len(g),rho=r,p=p))
    # weekday on all daily next-day returns
    D=pd.DataFrame(dl,columns=["coin","w","wd","f1","z","agit","trend"]).dropna(subset=["f1"])
    D["ex1"]=D["f1"]-D.groupby("coin")["f1"].transform("mean")
    out["weekday next-day ex (all bars)"]=D.groupby("wd")["ex1"].agg(n="size",mean="mean",t=lambda x:x.mean()/(x.std()/np.sqrt(len(x))))
    return out
