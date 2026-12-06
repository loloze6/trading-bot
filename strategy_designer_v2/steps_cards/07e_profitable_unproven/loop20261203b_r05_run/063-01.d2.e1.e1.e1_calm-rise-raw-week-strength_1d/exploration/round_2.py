def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy().reset_index(drop=True)
            b["coin"]=c; b["win"]=w
            b["ts"]=pd.to_datetime(b["timestamp"])
            b["dayk"]=b["ts"].dt.floor("D")
            b["inreg"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            lr=b["close"].pct_change(); sd=lr.rolling(30).std()
            for L in [1,3,5,10,20]:
                b[f"s{L}"]=(b["close"]/b["close"].shift(L)-1)/(sd*np.sqrt(L))
            for h in [3,5,10]:
                b[f"f{h}"]=b["close"].shift(-h)/b["close"]-1
            b["ret1"]=b["close"].shift(-1)/b["close"]-1
            b["pos"]=b["postRebalance_current_allocation"].fillna(0)
            b["idx"]=np.arange(len(b))
            b["year"]=b["ts"].dt.year
            rows.append(b)
    P=pd.concat(rows,ignore_index=True)
    def clus(G,x,y):
        G=G.dropna(subset=[x,y])
        if len(G)<20: return (np.nan,np.nan,len(G),0)
        X=G[x]-G[x].mean(); b=(X*(G[y]-G[y].mean())).sum()/(X**2).sum()
        e=G[y]-G[y].mean()-b*X
        s=(X*e).groupby(G["dayk"]).sum()
        se=np.sqrt((s**2).sum())/(X**2).sum()
        return (b,b/se,len(G),G["dayk"].nunique())
    res=[]
    for h in [3,5,10]:
        dr=P[P.idx%h==0].dropna(subset=[f"f{h}"]).groupby("coin")[f"f{h}"].mean()
        G=P[P.inreg&(P.idx%h==0)].copy(); G["ex"]=G[f"f{h}"]-G.coin.map(dr)
        for L in [1,3,5,10,20]:
            b,t,n,d=clus(G,f"s{L}","ex")
            Gp=G[G[f"s{L}"]>0]; bp,tp,np_,dp=clus(Gp,f"s{L}","ex")
            res.append({"h":h,"L":L,"slope_all":b,"t_all":t,"n":n,"days":d,"slope_pos":bp,"t_pos":tp,"n_pos":np_})
    out["lookback x horizon, day-clustered"]=pd.DataFrame(res)
    # 10-day horizon, L5: thirds by year
    h=10; dr=P[P.idx%h==0].dropna(subset=["f10"]).groupby("coin")["f10"].mean()
    G=P[P.inreg&(P.idx%h==0)].dropna(subset=["s5","f10"]).copy(); G["ex"]=G.f10-G.coin.map(dr)
    G["q"]=pd.qcut(G.s5,3,labels=["low","mid","top"])
    out["h10 L5 thirds by coin"]=G.pivot_table(index="coin",columns="q",values="ex",aggfunc="mean")
    out["h10 L5 thirds by year"]=G.pivot_table(index="year",columns="q",values="ex",aggfunc="mean")
    # top gain days: where
    R=P[P.inreg].dropna(subset=["ret1"]).copy(); R["gain"]=R.pos*R.ret1
    top=R.sort_values("gain",ascending=False).head(15)
    out["top15 gain days by coin/win"]=top.groupby(["coin","win"]).gain.agg(["size","sum"])
    out["top15 gain: mean s5 and pos"]=pd.Series({"s5":top.s5.mean(),"pos":top.pos.mean(),"all_s5":R.s5.mean(),"all_pos":R.pos.mean()})
    # gain by position size thirds
    Rp=R[R.pos>0].copy(); Rp["pq"]=pd.qcut(Rp.pos,3,labels=["small","mid","large"])
    out["gain by position third bps"]=Rp.groupby("pq").agg(n=("gain","size"),gain=("gain",lambda x:x.mean()*1e4),coin=("ret1",lambda x:x.mean()*1e4),s5=("s5","mean"))
    # forward coin return by s5 bucket at day level (overlapping, info)
    R["sq"]=pd.cut(R.s5,[-9,0,0.5,1,1.5,2,9])
    out["next-day coin ret by s5 bucket bps"]=R.groupby("sq").ret1.agg(["size",lambda x:x.mean()*1e4])
    return out
