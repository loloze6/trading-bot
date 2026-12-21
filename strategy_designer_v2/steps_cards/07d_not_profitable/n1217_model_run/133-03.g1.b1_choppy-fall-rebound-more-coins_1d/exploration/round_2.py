def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            b["coin"]=coin; b["win"]=w; b["pos"]=np.arange(len(b))
            b["r1"]=b["close"].shift(-1)/b["close"]-1
            b["rprev"]=b["close"]/b["close"].shift(1)-1
            for h in (2,3,5):
                b[f"r{h}"]=b["close"].shift(-h)/b["close"]-1
            b["ret20"]=b["close"]/b["close"].shift(20)-1
            b["vol60"]=b["rprev"].rolling(60,min_periods=20).std()
            b["z"]=b["rprev"]/b["vol60"]
            b["alloc"]=b["postRebalance_current_allocation"]
            b["dalloc"]=(b["alloc"]-b["previous_allocation"]).abs()
            b["gain"]=b["alloc"]*b["r1"]
            b["ts"]=pd.to_datetime(b["timestamp"])
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    for h in (1,2,3,5):
        m=B.groupby("coin")[f"r{h}"].mean()
        B[f"x{h}"]=B[f"r{h}"]-B["coin"].map(m)
    ch=B[B.regime_trend=="choppy"].copy()
    ch["down"]=ch.rprev<0; ch["fpos"]=ch.forecast>0
    out={}
    def summ(g,col="x1"):
        s=g[col].dropna()
        return pd.Series({"n":len(s),"mean%":s.mean()*100,"t":s.mean()/s.std()*np.sqrt(len(s)) if len(s)>2 else np.nan})
    out["choppy by down,fpos"]=ch.groupby(["down","fpos"]).apply(summ)
    d=ch[ch.fpos].copy()
    out["fpos by agitation"]=d.groupby("regime_agitation").apply(summ)
    out["up/flat choppy by agitation"]=ch[~ch.down].groupby("regime_agitation").apply(summ)
    d["zq"]=pd.qcut(d.z.rank(method="first"),5,labels=False)
    out["fpos by scaled-fall quintile (0=deepest)"]=d.groupby("zq").apply(lambda g: pd.concat([summ(g),pd.Series({"z":g.z.mean(),"alloc":g.alloc.mean(),"gain_bps":g.gain.mean()*1e4})]))
    d["tq"]=pd.qcut(d.ret20.rank(method="first"),3,labels=False)
    out["fpos by 20d return tercile"]=d.groupby("tq").apply(lambda g: pd.concat([summ(g),pd.Series({"ret20%":g.ret20.mean()*100})]))
    ch["tq"]=pd.qcut(ch.ret20.rank(method="first"),3,labels=False)
    out["nonsig choppy by 20d tercile"]=ch[~ch.fpos].groupby("tq").apply(summ)
    res={}
    for h in (1,2,3,5):
        g=ch[(ch.pos%h==0)]
        a=g[g.fpos][f"x{h}"].dropna(); b_=g[~g.fpos][f"x{h}"].dropna()
        res[h]={"n_sig":len(a),"sig%":a.mean()*100,"t_sig":a.mean()/a.std()*np.sqrt(len(a)),"nosig%":b_.mean()*100,"raw_sig%":g[g.fpos][f"r{h}"].mean()*100}
    out["horizons choppy grid"]=pd.DataFrame(res).T
    out["alloc by fpos"]=ch.groupby("fpos").agg(alloc_mean=("alloc","mean"),held=("alloc",lambda s:(s.abs()>1e-6).mean()),gain_bps=("gain",lambda s:s.mean()*1e4),turn=("dalloc","mean"))
    ch["year"]=ch.ts.dt.year
    out["fpos by year"]=ch[ch.fpos].groupby("year").apply(summ)
    B["day"]=B.ts.dt.floor("D")
    last=B.groupby(["coin","win","day"]).tail(1)
    last=last[last.regime_trend=="choppy"].sort_values(["win","day"])
    bd=last.groupby(["win","day"]).agg(g=("gain","mean"),c=("r1","mean"),ag=("regime_agitation",lambda s:(s=="agitated").mean()),al=("alloc","mean"),r20=("ret20","mean")).dropna().reset_index()
    bd["val"]=(1+bd["g"]).cumprod(); bd["dd"]=bd["val"]/bd["val"].cummax()-1
    i=bd["dd"].idxmin(); j=bd["val"][:i+1].idxmax()
    seg=bd.loc[j:i]
    out["deepest fall"]=pd.Series({"dd%":bd["dd"].min()*100,"days":len(seg),"wins":",".join(seg.win.unique()),"coin_mean_r_bps":seg.c.mean()*1e4,"agit_share":seg.ag.mean(),"alloc":seg.al.mean(),"r20%":seg.r20.mean()*100,"all_agit":bd.ag.mean(),"all_alloc":bd.al.mean(),"all_r20%":bd.r20.mean()*100})
    bd["a"]=bd.ag>0.5
    out["book days by agitation"]=bd.groupby("a").agg(n=("g","size"),g_bps=("g",lambda s:s.mean()*1e4),sd_bps=("g",lambda s:s.std()*1e4),c_bps=("c",lambda s:s.mean()*1e4),c_sd_bps=("c",lambda s:s.std()*1e4))
    out["book days by window"]=bd.groupby("win").agg(n=("g","size"),g_bps=("g",lambda s:s.mean()*1e4),c_bps=("c",lambda s:s.mean()*1e4),dd=("dd","min"))
    return out
