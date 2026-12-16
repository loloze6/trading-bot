def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            up = (c > c.shift(1)).astype(float)
            b["upshare"] = (v*up).rolling(20).sum()/v.rolling(20).sum()
            b["ret20"] = c/c.shift(20)-1
            b["r1"] = c.shift(-1)/c-1
            for h in (1,3,5,10,20):
                b[f"f{h}"] = c.shift(-h)/c-1
            b["pos"] = b["postRebalance_current_allocation"]
            b["rc"] = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            b["coin"]=coin; b["win"]=w; b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            b["i"]=np.arange(len(b))
            rows.append(b[["coin","win","year","i","close","upshare","ret20","r1","f1","f3","f5","f10","f20","pos","rc","forecast"]])
    d = pd.concat(rows)
    out = {}
    cm = d.groupby("coin")["r1"].mean()
    d["drift"] = d["coin"].map(cm)
    rc = d[d.rc & d.r1.notna()].copy()
    rc["g"] = rc.pos*rc.r1
    rc["mkt"] = rc.pos*rc.drift
    out["by_coin"] = rc.groupby("coin").agg(days=("g","size"), inpos=("pos",lambda x:(x>0).mean()), gain_sum=("g","sum"), mkt_sum=("mkt","sum"), coin_mean_r1=("r1","mean"))
    out["by_year"] = rc.groupby("year").agg(days=("g","size"), gain_sum=("g","sum"), mkt_sum=("mkt","sum"), coin_mean_r1=("r1","mean"))
    out["by_window"] = rc.groupby("win").agg(days=("g","size"), gain_sum=("g","sum"), coin_mean_r1=("r1","mean"))
    out["total_gain_vs_mkt"] = pd.Series({"gain_mean":rc.g.mean(),"mkt_mean":rc.mkt.mean(),"timing":rc.g.mean()-rc.mkt.mean(),
        "r1_inpos":rc.r1[rc.pos>0].mean(),"r1_flat":rc.r1[rc.pos<=0].mean(),"n_in":(rc.pos>0).sum(),"n_flat":(rc.pos<=0).sum(),
        "welch_t":stats.ttest_ind(rc.r1[rc.pos>0],rc.r1[rc.pos<=0],equal_var=False).statistic})
    # top days share
    s = rc.g.sort_values(ascending=False)
    out["top_share"] = pd.Series({"top10_of_total":s.head(10).sum()/s.sum(),"top30":s.head(30).sum()/s.sum(),"total":s.sum()})
    # horizons on grid, upshare and ret20 quintiles in regime
    res=[]
    for h in (1,3,5,10,20):
        g = d[d.rc & (d.i % h ==0)].dropna(subset=[f"f{h}","upshare","ret20"]).copy()
        g["ex"]=g[f"f{h}"]-g.groupby("coin")[f"f{h}"].transform("mean")
        for var in ("upshare","ret20","forecast"):
            sl = stats.linregress(g[var], g["ex"])
            res.append({"h":h,"var":var,"n":len(g),"slope":sl.slope,"t":sl.slope/sl.stderr,"corr":sl.rvalue})
    out["horizon_slopes"]=pd.DataFrame(res)
    g = d[d.rc & (d.i%5==0)].dropna(subset=["f5","upshare","ret20"]).copy()
    g["q"]=pd.qcut(g.upshare,5,labels=False)
    out["upshare_q_f5"]=g.groupby("q").agg(n=("f5","size"),us=("upshare","mean"),f5=("f5","mean"),ret20=("ret20","mean"))
    g["qr"]=pd.qcut(g.ret20,5,labels=False)
    out["ret20_q_f5"]=g.groupby("qr").agg(n=("f5","size"),r20=("ret20","mean"),f5=("f5","mean"))
    out["corr_upshare_ret20"]=float(d[d.rc][["upshare","ret20"]].corr().iloc[0,1])
    return out
