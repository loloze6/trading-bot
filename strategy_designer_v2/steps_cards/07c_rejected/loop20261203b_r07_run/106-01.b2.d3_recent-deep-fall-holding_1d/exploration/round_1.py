def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r1=c.pct_change()
            b["r1"]=r1
            b["maxfall"]=-r1.rolling(10).min()
            hi=b["high"].rolling(10).max(); lo=b["low"].rolling(10).min()
            b["rpos"]=(c-lo)/(hi-lo)
            b["ret5"]=c/c.shift(5)-1
            b["inreg"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            for h in [1,3,5,10]:
                b[f"f{h}"]=c.shift(-h)/c-1
            b["pos"]=np.arange(len(b)); b["coin"]=coin; b["w"]=w; b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin","w","year","pos","r1","maxfall","rpos","ret5","inreg","f1","f3","f5","f10"]])
    d=pd.concat(rows)
    out={}
    summ=[]
    for h in [1,3,5,10]:
        g=d[d.pos%h==0].copy()
        drift=g.groupby("coin")[f"f{h}"].mean()
        g["ex"]=g[f"f{h}"]-g.coin.map(drift)
        g=g[g.inreg].dropna(subset=["ex","maxfall","rpos"])
        for name,x in [("maxfall",g.maxfall),("lowpos",-g.rpos),("ret5neg",-g.ret5)]:
            s=stats.linregress(x,g.ex)
            summ.append({"h":h,"x":name,"n":len(g),"slope_t":s.slope/s.stderr,"mean_ex":g.ex.mean(),"t_mean":g.ex.mean()/(g.ex.std()/np.sqrt(len(g)))})
        dn=g[g.r1<0]; up=g[g.r1>0]
        for nm,sub in [("lowpos_down",dn),("lowpos_up",up)]:
            s=stats.linregress(-sub.rpos,sub.ex)
            summ.append({"h":h,"x":nm,"n":len(sub),"slope_t":s.slope/s.stderr,"mean_ex":sub.ex.mean(),"t_mean":sub.ex.mean()/(sub.ex.std()/np.sqrt(len(sub)))})
        if h in (3,10):
            g["mfq"]=pd.qcut(g.maxfall,3,labels=["lo","mid","hi"])
            g["rpq"]=pd.qcut(g.rpos,3,labels=["low","mid","high"])
            out[f"h{h} by maxfall tercile"]=g.groupby("mfq").ex.agg(["count","mean"])
            out[f"h{h} by rpos tercile x downday"]=g.groupby(["rpq",g.r1<0]).ex.agg(["count","mean"])
            out[f"h{h} by coin"]=g.groupby("coin").ex.agg(["count","mean"])
            out[f"h{h} by year"]=g.groupby("year").ex.agg(["count","mean"])
            out[f"h{h} coin slope maxfall"]=g.groupby("coin").apply(lambda s: pd.Series({"n":len(s),"corr":np.corrcoef(s.maxfall,s.ex)[0,1]}))
    out["summary"]=pd.DataFrame(summ)
    return out
