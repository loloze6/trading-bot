def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in [1,2,3,5,10]:
            vals=[]
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c)-h, h)
                vals.extend(list(c[idx+h]/c[idx]-1))
            drift[(coin,h)] = (np.mean(vals), np.std(vals))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            oc = b[[f"other_close_{k}" for k in range(1,12)]]
            oret = (oc/oc.shift(1)-1).mean(axis=1).values
            cret = b["close"].pct_change().values
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            n=len(b)
            for i in range(0,n):
                r={"coin":coin,"w":w,"i":i,"yr":yr[i],"fc":b["forecast"].iloc[i],
                   "gap":cret[i]-oret[i],"oth":oret[i],
                   "trend":b["regime_trend"].iloc[i],"agit":b["regime_agitation"].iloc[i],
                   "day":str(b["timestamp"].iloc[i])[:10]}
                for h in [1,2,3,5,10]:
                    r[f"r{h}"]= c[i+h]/c[i]-1-drift[(coin,h)][0] if i+h<n else np.nan
                rows.append(r)
    df=pd.DataFrame(rows)
    def tday(s, days):
        d=pd.DataFrame({"v":s.values,"d":days.values}).dropna()
        g=d.groupby("d")["v"].sum()
        if len(g)<3: return np.nan
        return d["v"].mean()/ (g.std(ddof=1)*np.sqrt(len(g))/len(d))
    out={}
    sit = df[(df.gap<0)&(df.oth<=0)]
    grid2 = sit[sit.i%2==0]
    # horizons
    hz=[]
    for h in [1,2,3,5,10]:
        g=sit[sit.i%h==0]
        hz.append({"h":h,"n":g[f"r{h}"].notna().sum(),"mean%":100*g[f"r{h}"].mean(),"t":tday(g[f"r{h}"],g.day)})
    out["situation by horizon (grid h)"]=pd.DataFrame(hz)
    # baseline: other situations, 2d
    base=[]
    for name,m in [("gap<0,oth<=0",(df.gap<0)&(df.oth<=0)),("gap<0,oth>0",(df.gap<0)&(df.oth>0)),
                   ("gap>0,oth<=0",(df.gap>0)&(df.oth<=0)),("gap>0,oth>0",(df.gap>0)&(df.oth>0))]:
        g=df[m&(df.i%2==0)]
        base.append({"cell":name,"n":g.r2.notna().sum(),"mean%":100*g.r2.mean(),"t":tday(g.r2,g.day)})
    out["2d by cell"]=pd.DataFrame(base)
    def grp(col):
        res=[]
        for k,g in grid2.groupby(col):
            res.append({col:k,"n":g.r2.notna().sum(),"mean%":100*g.r2.mean(),"t":tday(g.r2,g.day)})
        return pd.DataFrame(res)
    out["by trend"]=grp("trend"); out["by agit"]=grp("agit"); out["by coin"]=grp("coin"); out["by year"]=grp("yr")
    g=grid2.copy()
    g["gapq"]=pd.qcut(g.gap,4,labels=["deep","q2","q3","shallow"])
    g["othq"]=pd.qcut(g.oth,4,labels=["deepfall","q2","q3","smallfall"])
    res=[]
    for a in ["gapq","othq"]:
        for k,gg in g.groupby(a):
            res.append({"by":a,"q":k,"n":gg.r2.notna().sum(),"mean%":100*gg.r2.mean(),"t":tday(gg.r2,gg.day)})
    out["by quartile 2d"]=pd.DataFrame(res)
    res=[]
    for a in ["gapq","othq"]:
        for k,gg in g.groupby(a):
            g5=gg[gg.i%5==0] if False else gg
            res.append({"by":a,"q":k,"mean5%":100*gg.r5.mean(),"t5":tday(gg.r5,gg.day),"mean10%":100*gg.r10.mean()})
    out["by quartile 5/10d (overlap-ish)"]=pd.DataFrame(res)
    # trend x agit 5d
    res=[]
    for (a,b_),gg in sit[sit.i%5==0].groupby(["trend","agit"]):
        res.append({"trend":a,"agit":b_,"n":gg.r5.notna().sum(),"mean5%":100*gg.r5.mean(),"t":tday(gg.r5,gg.day)})
    out["5d by trend x agit"]=pd.DataFrame(res)
    return out
