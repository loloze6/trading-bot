def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in [1,2]:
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
            for i in range(n):
                r={"coin":coin,"w":w,"i":i,"yr":yr[i],"fc":b["forecast"].iloc[i],
                   "gap":cret[i]-oret[i],"oth":oret[i],
                   "trend":b["regime_trend"].iloc[i],"agit":b["regime_agitation"].iloc[i],
                   "day":str(b["timestamp"].iloc[i])[:10],"usual1":drift[(coin,1)][1]}
                for h in [1,2]:
                    r[f"r{h}"]= c[i+h]/c[i]-1-drift[(coin,h)][0] if i+h<n else np.nan
                    r[f"raw{h}"]= c[i+h]/c[i]-1 if i+h<n else np.nan
                rows.append(r)
    df=pd.DataFrame(rows)
    def tday(s, days):
        d=pd.DataFrame({"v":s.values,"d":days.values}).dropna()
        g=d.groupby("d")["v"].sum()
        if len(g)<3: return np.nan
        return d["v"].mean()/ (g.std(ddof=1)*np.sqrt(len(g))/len(d))
    def summ(g,col="r1"):
        s=g[col]
        return {"n":s.notna().sum(),"days":g.loc[s.notna(),"day"].nunique(),"mean%":100*s.mean(),"median%":100*s.median(),
                "t":tday(s,g.day),"share>0":(s>0).mean()}
    out={}
    sit=df[(df.gap<0)&(df.oth<=0)].copy()
    out["1d situation"]=pd.DataFrame([summ(sit)])
    out["1d situation raw total"]=pd.DataFrame([summ(sit,"raw1")])
    # trimmed (clip at 3 usual moves)
    s2=sit.copy(); s2["rc"]=s2.r1.clip(-3*s2.usual1,3*s2.usual1)
    out["1d clipped at 3 usual"]=pd.DataFrame([summ(s2,"rc")])
    # gap in units of usual move: quintiles
    sit["gapz"]=sit.gap/sit.usual1; sit["othz"]=sit.oth/sit.usual1
    sit["gq"]=pd.qcut(sit.gapz,5,labels=["g1deep","g2","g3","g4","g5shallow"])
    sit["oq"]=pd.qcut(sit.othz,5,labels=["o1deep","o2","o3","o4","o5small"])
    res=[]
    for a in ["gq","oq"]:
        for k,g in sit.groupby(a,observed=True):
            d=summ(g); d["by"]=a; d["q"]=k; res.append(d)
    out["1d by quintile"]=pd.DataFrame(res)
    res=[]
    for k,g in sit.groupby(["gq"],observed=True):
        for k2,g2 in g.groupby(g.oq.isin(["o1deep","o2"]),observed=True):
            d=summ(g2); d["gq"]=k[0] if isinstance(k,tuple) else k; d["deepfall"]=k2; res.append(d)
    out["1d gap x fall"]=pd.DataFrame(res)
    # combined score rank correlation
    sit["score"]=-(sit.gapz)+(-sit.othz)
    x=sit.dropna(subset=["r1"])
    from scipy.stats import spearmanr
    out["1d spearman gapz,othz,score vs r1"]=pd.DataFrame([{"gap":spearmanr(-x.gapz,x.r1)[0],"fall":spearmanr(-x.othz,x.r1)[0],"score":spearmanr(x.score,x.r1)[0],"n":len(x)}])
    for col in ["yr","coin","trend","agit"]:
        res=[]
        for k,g in sit.groupby(col):
            d=summ(g); d[col]=k; res.append(d)
        out["1d by "+col]=pd.DataFrame(res)
    # mirror: gap<0 on rising days, 1d
    out["1d gap<0 oth>0"]=pd.DataFrame([summ(df[(df.gap<0)&(df.oth>0)])])
    out["1d gap>0 oth<=0"]=pd.DataFrame([summ(df[(df.gap>0)&(df.oth<=0)])])
    # all underruns graded: deep gap regardless of oth
    a=df[df.gap<0].copy(); a["gapz"]=a.gap/a.usual1
    a["gq"]=pd.qcut(a.gapz,5,labels=["g1deep","g2","g3","g4","g5"])
    res=[]
    for k,g in a.groupby("gq",observed=True):
        d=summ(g); d["q"]=k; res.append(d)
    out["1d all underruns by gap quintile"]=pd.DataFrame(res)
    return out
