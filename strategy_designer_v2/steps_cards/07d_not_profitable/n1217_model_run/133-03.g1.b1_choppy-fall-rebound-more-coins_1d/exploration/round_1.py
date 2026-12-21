def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            b["coin"]=coin; b["win"]=w; b["pos"]=np.arange(len(b))
            b["r1"]=b["close"].shift(-1)/b["close"]-1
            b["rprev"]=b["close"]/b["close"].shift(1)-1
            for h in (2,3,5):
                b[f"r{h}"]=b["close"].shift(-h)/b["close"]-1
            b["raw"]=b.get("debug_info.components.scaled_fall.last_history_value")
            b["alloc"]=b["postRebalance_current_allocation"]
            b["gain"]=b["alloc"]*b["r1"]
            b["ts"]=pd.to_datetime(b["timestamp"])
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    mu={h:B.groupby("coin")[f"r{h}"].mean() for h in (1,2,3,5)}
    for h in (1,2,3,5):
        B[f"x{h}"]=B[f"r{h}"]-B["coin"].map(mu[h])
    ch=B[B.regime_trend=="choppy"]
    out={}
    def summ(g,col="x1"):
        s=g[col].dropna(); 
        return pd.Series({"n":len(s),"mean%":s.mean()*100,"t":s.mean()/s.std()*np.sqrt(len(s)) if len(s)>2 else np.nan})
    ch=ch.assign(down=ch.rprev<0, fpos=ch.forecast>0)
    out["choppy by down/fpos"]=ch.groupby(["down","fpos"]).apply(summ)
    d=ch[ch.fpos]
    out["fpos by agitation"]=d.groupby("regime_agitation").apply(summ)
    out["nonsig choppy by agitation"]=ch[~ch.down].groupby("regime_agitation").apply(summ)
    d=d.assign(q=pd.qcut(d.forecast.rank(method="first"),5,labels=False))
    out["fpos by forecast quintile"]=d.groupby("q").apply(lambda g: pd.concat([summ(g),pd.Series({"fc":g.forecast.mean(),"raw":g.raw.mean(),"alloc":g.alloc.mean()})]))
    # longer horizons non-overlapping grid
    res={}
    for h in (1,2,3,5):
        g=ch[(ch.pos%h==0)]
        a=g[g.fpos][f"x{h}"].dropna(); b_=g[~g.fpos][f"x{h}"].dropna()
        res[h]={"n_sig":len(a),"sig%":a.mean()*100,"t_sig":a.mean()/a.std()*np.sqrt(len(a)),"nosig%":b_.mean()*100,"raw_sig%":(g[g.fpos][f"r{h}"]).mean()*100}
    out["horizons choppy grid"]=pd.DataFrame(res).T
    # allocation on choppy bars by forecast
    out["alloc by fpos"]=ch.groupby("fpos").agg(alloc_mean=("alloc","mean"),held_share=("alloc",lambda s:(s.abs()>1e-6).mean()),gain_bps=("gain",lambda s:s.mean()*1e4))
    # by year
    ch2=ch.assign(year=ch.ts.dt.year)
    out["fpos by year"]=ch2[ch2.fpos].groupby("year").apply(summ)
    out["held gain by year bps"]=ch2.groupby("year").apply(lambda g: pd.Series({"gain_bps":g.gain.mean()*1e4,"coin_bps":g.r1.mean()*1e4,"n":len(g)}))
    # turnover cost
    out["mean |alloc change| choppy"]=float((ch.alloc-ch.previous_allocation).abs().mean())
    # book on regime days; drawdown
    B["day"]=B.ts.dt.floor("D")
    last=B.groupby(["coin","win","day"]).tail(1)
    last=last[last.regime_trend=="choppy"].sort_values(["win","day"])
    bd=last.groupby(["win","day"]).agg(g=("gain","mean"),c=("r1","mean"),ag=("regime_agitation",lambda s:(s=="agitated").mean()),al=("alloc","mean")).dropna().reset_index()
    bd["eq"]=(1+bd.g).cumprod(); bd["dd"]=bd.eq/bd.eq.cummax()-1
    i=bd.dd.idxmin(); j=bd.eq[:i+1].idxmax()
    seg=bd.loc[j:i]
    out["deepest fall"]=pd.Series({"dd%":bd.dd.min()*100,"days":len(seg),"wins":",".join(seg.win.unique()),"coin_mean_r%":seg.c.mean()*100,"agit_share":seg.ag.mean(),"alloc":seg.al.mean(),"all_agit":bd.ag.mean(),"all_alloc":bd.al.mean()})
    out["book by agitation day"]=bd.assign(a=bd.ag>0.5).groupby("a").agg(n=("g","size"),g_bps=("g",lambda s:s.mean()*1e4),sd=("g","std"),c_bps=("c",lambda s:s.mean()*1e4))
    return out
