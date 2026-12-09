def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            b["r1"]=c.shift(-1)/c-1
            for h in [7,14]:
                b[f"f{h}"]=c.shift(-h)/c-1
            b["rise28"]=c/c.shift(28)-1
            d=c.pct_change()
            up=d.clip(lower=0)
            top3=d.rolling(28).apply(lambda x: np.sort(np.clip(x,0,None))[-3:].sum(),raw=True)
            sumup=up.rolling(28).sum()
            b["jshare_raw"]=top3/sumup
            b["upfrac"]=(d>0).rolling(28).mean()
            b["vol28"]=d.rolling(28).std()
            b["rz"]=b["rise28"]/(b["vol28"]*np.sqrt(28))
            b["pos"]=b["postRebalance_current_allocation"].astype(float)
            b["coin"]=coin; b["w"]=w; b["i"]=np.arange(len(b))
            b["ts"]=pd.to_datetime(b["timestamp"]); b["year"]=b.ts.dt.year
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    mu=B.groupby("coin")["r1"].mean()
    B["gain"]=B["pos"]*B["r1"]; B["mkt"]=B["pos"]*B["coin"].map(mu)
    out={}
    A=B[B.regime_agitation=="agitated"].dropna(subset=["r1"])
    A17=A[A.year!=2017]
    out["book ex2017"]=pd.Series({"n":len(A17),"gain_bps":A17.gain.mean()*1e4,"mkt_bps":A17.mkt.mean()*1e4,"t":stats.ttest_1samp(A17.gain,0).statistic})
    def clt(g,col="ex"):
        s=g.groupby("ts")[col].sum(); n=g.groupby("ts").size()
        m=g[col].mean(); dev=(g[col]-m).groupby(g.ts).sum()
        se=np.sqrt((dev**2).sum())/len(g)
        return m/se if se>0 else np.nan
    res={}
    for h in [7,14]:
        G=B[(B.i%h==0)&(B.regime_agitation=="agitated")].dropna(subset=[f"f{h}","rise28","jshare_raw","rz"])
        mh=B[B.i%h==0].groupby("coin")[f"f{h}"].mean()
        G=G.assign(ex=G[f"f{h}"]-G.coin.map(mh))
        U=G[G.rise28>0]
        res[f"h{h} up all"]={"mean":U.ex.mean(),"tday":clt(U),"n":len(U),"days":U.ts.nunique()}
        res[f"h{h} up ex2017"]={"mean":U[U.year!=2017].ex.mean(),"tday":clt(U[U.year!=2017]),"n":(U.year!=2017).sum(),"days":U[U.year!=2017].ts.nunique()}
        for q,gq in U.groupby(pd.qcut(U.jshare_raw,3,labels=["smooth","mid","jumpy"])):
            res[f"h{h} up js {q}"]={"mean":gq.ex.mean(),"tday":clt(gq),"n":len(gq),"days":gq.ts.nunique()}
        for q,gq in G.groupby(pd.qcut(G.rz,4,labels=["q1low","q2","q3","q4high"])):
            res[f"h{h} rz {q}"]={"mean":gq.ex.mean(),"tday":clt(gq),"n":len(gq),"days":gq.ts.nunique()}
        for x in ["rz","upfrac","jshare_raw"]:
            s=stats.linregress(G[x],G.ex); res[f"h{h} slope {x}"]={"mean":s.slope,"tday":s.slope/s.stderr,"n":len(G),"days":G.ts.nunique()}
        s=stats.linregress(G[G.year!=2017].rz,G[G.year!=2017].ex); res[f"h{h} slope rz ex2017"]={"mean":s.slope,"tday":s.slope/s.stderr,"n":(G.year!=2017).sum(),"days":0}
        for y,gy in U.groupby("year"):
            res[f"h{h} up y{y}"]={"mean":gy.ex.mean(),"tday":np.nan,"n":len(gy),"days":gy.ts.nunique()}
    out["tests"]=pd.DataFrame(res).T
    # calm comparison
    G=B[(B.i%14==0)&(B.regime_agitation=="calm")].dropna(subset=["f14","rz"])
    mh=B[B.i%14==0].groupby("coin")["f14"].mean(); G=G.assign(ex=G.f14-G.coin.map(mh))
    s=stats.linregress(G.rz,G.ex)
    out["calm h14 rz"]=pd.Series({"slope":s.slope,"t":s.slope/s.stderr,"n":len(G),"up mean":G[G.rise28>0].ex.mean()})
    return out
