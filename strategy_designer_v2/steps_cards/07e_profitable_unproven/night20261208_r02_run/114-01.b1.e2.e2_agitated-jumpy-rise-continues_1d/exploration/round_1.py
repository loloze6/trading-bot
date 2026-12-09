def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            b["r1"]=c.shift(-1)/c-1
            for h in [3,7,14,28]:
                b[f"f{h}"]=c.shift(-h)/c-1
            b["rise28"]=c/c.shift(28)-1
            b["ret7"]=c/c.shift(7)-1
            b["pos"]=b["postRebalance_current_allocation"].astype(float)
            b["coin"]=coin; b["w"]=w; b["i"]=np.arange(len(b))
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            b["js"]=b.get("debug_info.components.jump_share.last_history_value")
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    mu=B.groupby("coin")["r1"].mean()
    B["mu"]=B["coin"].map(mu)
    B["gain"]=B["pos"]*B["r1"]
    B["mkt"]=B["pos"]*B["mu"]
    A=B[B["regime_agitation"]=="agitated"].dropna(subset=["r1"])
    out={}
    out["agitated split"]=pd.Series({"bars":len(A),"mean gain bps":A.gain.mean()*1e4,"mkt part bps":A.mkt.mean()*1e4,
        "share in pos":(A.pos.abs()>0).mean(),"t gain":stats.ttest_1samp(A.gain,0).statistic})
    def summ(g):
        return pd.Series({"n":len(g),"inpos":(g.pos.abs()>0).mean(),"gain_bps":g.gain.mean()*1e4,"mkt_bps":g.mkt.mean()*1e4,
                          "sum_gain":g.gain.sum(),"coin_r1_bps":g.r1.mean()*1e4})
    out["by coin"]=A.groupby("coin").apply(summ)
    out["by year"]=A.groupby("year").apply(summ)
    out["by trend"]=A.groupby("regime_trend").apply(summ)
    g=A.gain.sort_values(ascending=False)
    out["top days share"]=pd.Series({"top10":g.head(10).sum()/g.sum(),"top30":g.head(30).sum()/g.sum(),"total":g.sum()})
    # predictive tests on non-overlapping grids, agitated
    res={}
    for h in [3,7,14,28]:
        G=B[(B.i%h==0)&(B.regime_agitation=="agitated")].dropna(subset=[f"f{h}","rise28"])
        mh=B[B.i%h==0].groupby("coin")[f"f{h}"].mean()
        G=G.assign(ex=G[f"f{h}"]-G.coin.map(mh))
        for x in ["rise28","forecast","ret7"]:
            s=stats.linregress(G[x],G["ex"])
            res[f"h{h} {x}"]={"slope":s.slope,"t":s.slope/s.stderr,"n":len(G)}
        Gp=G[G.rise28>0]
        res[f"h{h} up: mean ex"]={"slope":Gp.ex.mean(),"t":stats.ttest_1samp(Gp.ex,0).statistic,"n":len(Gp)}
        Gn=G[G.rise28<=0]
        res[f"h{h} down: mean ex"]={"slope":Gn.ex.mean(),"t":stats.ttest_1samp(Gn.ex,0).statistic,"n":len(Gn)}
    out["predictive"]=pd.DataFrame(res).T
    # by trend within agitated, h14 rise28 slope
    r2={}
    G=B[(B.i%14==0)&(B.regime_agitation=="agitated")].dropna(subset=["f14","rise28"])
    mh=B[B.i%14==0].groupby("coin")["f14"].mean(); G=G.assign(ex=G.f14-G.coin.map(mh))
    for tr,gg in G.groupby("regime_trend"):
        if len(gg)>10:
            s=stats.linregress(gg.rise28,gg.ex)
            r2[tr]={"slope":s.slope,"t":s.slope/s.stderr,"n":len(gg),"mean_ex":gg.ex.mean()}
    out["h14 by trend"]=pd.DataFrame(r2).T
    return out
