def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.rolling(60,min_periods=20).std()
            z=r/sd
            # rolling lag-1 autocorr past 60
            rl=r.shift(1)
            ac=r.rolling(60,min_periods=30).corr(rl)
            # 5-day past return scaled
            r5=c/c.shift(5)-1
            z5=r5/(sd*np.sqrt(5))
            for h in (1,3,5):
                b[f"f{h}"]=c.shift(-h)/c-1
            b["z"]=z; b["ac"]=ac; b["z5"]=z5; b["r"]=r
            b["pos"]=np.arange(len(b))
            b["coin"]=coin; b["win"]=w
            b["reg"]=b["regime_trend"].astype(str)+" "+b["regime_agitation"].astype(str)
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["alloc"]=b["postRebalance_current_allocation"]
            rows.append(b[["coin","win","pos","z","ac","z5","r","f1","f3","f5","reg","regime_trend","regime_agitation","wd","alloc","forecast"]])
    d=pd.concat(rows,ignore_index=True)
    # coin drift per horizon on grid
    out={}
    def grid(h): return d[d["pos"]%h==0].dropna(subset=[f"f{h}"])
    for h in (1,3,5):
        g=grid(h)
        dr=g.groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"]=d[f"f{h}"]-d["coin"].map(dr)
    def summ(g,col):
        x=g[col].dropna()
        n=len(x)
        return pd.Series({"n":n,"mean%":100*x.mean() if n else np.nan,"t":x.mean()/(x.std()/np.sqrt(n)) if n>2 else np.nan})
    # 1: next-day excess by z bucket and regime
    g=d.dropna(subset=["z","x1"]).copy()
    g["zb"]=pd.cut(g["z"],[-99,-2,-1,0,1,2,99])
    out["x1 by z bucket"]=g.groupby("zb").apply(lambda s:summ(s,"x1"))
    out["x1 by regime x zb (deep falls/rises)"]=g[(g.z<-1.5)|(g.z>1.5)].assign(sgn=np.sign(g.z)).groupby(["reg","sgn"]).apply(lambda s:summ(s,"x1"))
    # 3- and 5-day after |z|>1.5 by sign
    for h in (3,5):
        gh=d[d.pos%h==0].dropna(subset=["z",f"x{h}"])
        gh=gh[gh.z.abs()>1.5]
        out[f"x{h} after big day by sign, regime trend"]=gh.assign(sgn=np.sign(gh.z)).groupby(["regime_trend","sgn"]).apply(lambda s:summ(s,f"x{h}"))
    # brief theme: bet sign(r)*sign(ac) next day
    g2=d.dropna(subset=["ac","r","x1"]).copy()
    g2["bet"]=np.sign(g2.r)*np.sign(g2.ac)*g2.x1
    g2["acb"]=pd.cut(g2["ac"],[-1,-0.2,-0.1,0,0.1,0.2,1])
    out["theme: signed bet by ac bucket"]=g2.groupby("acb").apply(lambda s:summ(s,"bet"))
    # weekday
    out["x1 by weekday"]=d.dropna(subset=["x1"]).groupby("wd").apply(lambda s:summ(s,"x1"))
    # 5-day past scaled move, next 5 days
    g5=d[d.pos%5==0].dropna(subset=["z5","x5"]).copy()
    g5["b"]=pd.cut(g5.z5,[-99,-2,-1,0,1,2,99])
    out["x5 by past 5d scaled move"]=g5.groupby("b").apply(lambda s:summ(s,"x5"))
    out["x5 by past5d in choppy agitated"]=g5[g5.reg=="choppy agitated"].groupby("b").apply(lambda s:summ(s,"x5"))
    # book: position days in regime returns
    dd=d[d.alloc.fillna(0)>0]
    out["held: x1 times alloc by z bucket"]=dd.assign(zb=pd.cut(dd.z,[-99,-2.5,-1.5,-1,0,99])).groupby("zb").apply(lambda s:summ(s.assign(p=s.x1*s.alloc),"p"))
    out["regime share bars"]=d["reg"].value_counts()
    return out
