def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    rows = []
    # per coin-day panel
    for c in bars:
        allr = []
        for w, b in bars[c].items():
            b = b.copy()
            b["ret1"] = b["close"].shift(-1)/b["close"]-1
            allr.append(b["ret1"].dropna())
        mu = pd.concat(allr).mean()
        for w, b in bars[c].items():
            b = b.copy().reset_index(drop=True)
            b["ret1"] = b["close"].shift(-1)/b["close"]-1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["bv"] = b["postRebalance_total_value"]
            b["bret"] = b["bv"].shift(-1)/b["bv"]-1
            b["inreg"] = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["coin"]=c; b["win"]=w; b["mu"]=mu
            # scaled 5-day return raw
            lr = b["close"].pct_change()
            sd = lr.rolling(30).std()
            b["s5"] = (b["close"]/b["close"].shift(5)-1)/(sd*np.sqrt(5))
            for h in [1,3,5,10,20]:
                b[f"f{h}"] = b["close"].shift(-h)/b["close"]-1
            b["idx"]=np.arange(len(b))
            rows.append(b)
    P = pd.concat(rows, ignore_index=True)
    R = P[P.inreg].dropna(subset=["ret1"])
    R = R.assign(mkt=R.pos*R.mu, timing=R.pos*(R.ret1-R.mu), gain=R.pos*R.ret1)
    out["regime coin-days, mean gain/market/timing bps"] = pd.Series({
        "n":len(R),"gain":R.gain.mean()*1e4,"market":R.mkt.mean()*1e4,"timing":R.timing.mean()*1e4,
        "t_gain":stats.ttest_1samp(R.gain,0).statistic,"t_timing":stats.ttest_1samp(R.timing,0).statistic,
        "share_in_pos":(R.pos!=0).mean(),"mean_pos":R.pos.mean()})
    out["by coin"] = R.groupby("coin").agg(n=("gain","size"),gain_bps=("gain",lambda x:x.mean()*1e4),
        mkt_bps=("mkt",lambda x:x.mean()*1e4),timing_bps=("timing",lambda x:x.mean()*1e4),
        sum_gain=("gain","sum"),coin_bps=("ret1",lambda x:x.mean()*1e4))
    out["by window"] = R.groupby("win").agg(n=("gain","size"),sum_gain=("gain","sum"),
        timing_sum=("timing","sum"),coin_bps=("ret1",lambda x:x.mean()*1e4))
    out["by year"] = R.groupby("year").agg(n=("gain","size"),sum_gain=("gain","sum"),timing_sum=("timing","sum"))
    # top days concentration
    g = R.gain.sort_values(ascending=False)
    out["concentration"] = pd.Series({"total":g.sum(),"top10":g.head(10).sum(),"top30":g.head(30).sum(),"bottom10":g.tail(10).sum()})
    # horizon relation on 5-bar grid in regime: raw s5 (all signs) vs forward excess
    res=[]
    for h in [1,3,5,10,20]:
        G = P[P.inreg & (P.idx % h ==0)].dropna(subset=["s5",f"f{h}"]).copy()
        # drift per coin for horizon h on grid all windows
        dr = P[P.idx%h==0].dropna(subset=[f"f{h}"]).groupby("coin")[f"f{h}"].mean()
        G["ex"]=G[f"f{h}"]-G.coin.map(dr)
        sl = stats.linregress(G.s5,G.ex)
        pos = G[G.s5>0]; neg=G[G.s5<=0]
        q = pd.qcut(G.s5,3,labels=False)
        res.append({"h":h,"n":len(G),"slope_all":sl.slope,"t_all":sl.slope/sl.stderr,
            "ex_pos":pos.ex.mean(),"ex_neg":neg.ex.mean(),"t_pos_minus_neg":stats.ttest_ind(pos.ex,neg.ex,equal_var=False).statistic,
            "ex_low3":G.ex[q==0].mean(),"ex_mid3":G.ex[q==1].mean(),"ex_top3":G.ex[q==2].mean(),"raw_mean":G[f"f{h}"].mean(),"t_raw":stats.ttest_1samp(G[f"f{h}"],0).statistic})
    out["horizons in regime"] = pd.DataFrame(res)
    # regime-day coin returns vs other days
    P2=P.dropna(subset=["ret1"])
    P2["reg"]=P2.regime_trend.astype(str)+"_"+P2.regime_agitation.astype(str)
    out["coin daily ret by regime bps"]=P2.groupby("reg").ret1.agg(["size",lambda x:x.mean()*1e4])
    return out
