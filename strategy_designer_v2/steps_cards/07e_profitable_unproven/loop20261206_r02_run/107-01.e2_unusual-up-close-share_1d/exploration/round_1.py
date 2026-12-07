def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        allc = []
        for w, b in wins.items():
            c = b["close"].values
            allc.append(pd.Series(c).pct_change().dropna())
        mean_d = pd.concat(allc).mean() if allc else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.shift(-1)/c - 1
            pos = b["postRebalance_current_allocation"].astype(float)
            inreg = (b["regime_trend"]=="rising") & (b["regime_agitation"]=="calm")
            up = (c.diff() > 0).astype(float)
            sh20 = up.rolling(20).mean(); sh60 = up.rolling(60).mean()
            ret20 = c/c.shift(20)-1
            d = pd.DataFrame({"coin":coin,"win":w,"i":np.arange(len(b)),"pos":pos,"r1":r1,
                              "inreg":inreg,"fc":b["forecast"].astype(float),
                              "raw":b.get("debug_info.components.upshare_excess.last_history_value"),
                              "ex":sh20-sh60,"sh20":sh20,"ret20":ret20,"mean_d":mean_d,
                              "year":pd.to_datetime(b["timestamp"]).dt.year})
            for h in [1,3,5,10,20]:
                d[f"f{h}"] = c.shift(-h)/c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.inreg & D.r1.notna()].copy()
    R["gain"] = R.pos*R.r1
    R["drift"] = R.pos*R.mean_d
    out["book_total"] = pd.Series({"coinday_n":len(R),"mean_gain_bps":R.gain.mean()*1e4,
        "mean_drift_bps":R.drift.mean()*1e4,"mean_pos":R.pos.mean(),"hold_mean_bps":R.r1.mean()*1e4})
    out["by_coin"] = R.groupby("coin").agg(n=("gain","size"),sum_gain=("gain","sum"),
        mean_gain_bps=("gain",lambda x:x.mean()*1e4),hold_bps=("r1",lambda x:x.mean()*1e4),
        drift_sum=("drift","sum"))
    out["by_window"] = R.groupby("win").agg(n=("gain","size"),sum_gain=("gain","sum"),
        hold_bps=("r1",lambda x:x.mean()*1e4))
    out["by_year"] = R.groupby("year").agg(n=("gain","size"),sum_gain=("gain","sum"),hold_bps=("r1",lambda x:x.mean()*1e4))
    # gain concentration
    g = R.gain.sort_values(ascending=False)
    out["top_concentration"] = pd.Series({"total":g.sum(),"top20":g.head(20).sum(),"top50":g.head(50).sum()})
    # in vs out of position within regime
    R["held"] = R.pos.abs()>1e-6
    out["held_vs_not"] = R.groupby("held").agg(n=("r1","size"),r1_bps=("r1",lambda x:x.mean()*1e4),
        f10=("f10",lambda x:x.mean()*100))
    # grid analysis in regime, horizon 10 by ex quintile
    G = D[D.inreg & (D.i % 10 == 0)].dropna(subset=["ex"]).copy()
    G["q"] = pd.qcut(G.ex.rank(method="first"),5,labels=False)
    out["ex_quintile_fwd_pct"] = G.groupby("q").agg(n=("ex","size"),ex=("ex","mean"),ret20=("ret20","mean"),
        f1=("f1",lambda x:x.mean()*100),f5=("f5",lambda x:x.mean()*100),
        f10=("f10",lambda x:x.mean()*100),f20=("f20",lambda x:x.mean()*100))
    G["q20"] = pd.qcut(G.ret20.rank(method="first"),5,labels=False)
    out["ret20_quintile_fwd_pct"] = G.groupby("q20").agg(n=("ex","size"),ret20=("ret20","mean"),
        f5=("f5",lambda x:x.mean()*100),f10=("f10",lambda x:x.mean()*100),f20=("f20",lambda x:x.mean()*100))
    G["qs"] = pd.qcut(G.sh20.rank(method="first"),5,labels=False)
    out["sh20_quintile_fwd_pct"] = G.groupby("qs").agg(n=("ex","size"),sh20=("sh20","mean"),
        f5=("f5",lambda x:x.mean()*100),f10=("f10",lambda x:x.mean()*100),f20=("f20",lambda x:x.mean()*100))
    # regression corrs
    res = {}
    for h in [1,3,5,10,20]:
        gg = D[D.inreg & (D.i % h == 0)].dropna(subset=["ex",f"f{h}","ret20"])
        sl = stats.linregress(gg.ex, gg[f"f{h}"])
        res[f"h{h}"] = {"n":len(gg),"slope_t_ex":sl.slope/sl.stderr,
                        "t_ret20":(lambda s:s.slope/s.stderr)(stats.linregress(gg.ret20,gg[f"f{h}"])),
                        "t_sh20":(lambda s:s.slope/s.stderr)(stats.linregress(gg.sh20,gg[f"f{h}"]))}
    out["slopes_by_horizon"] = pd.DataFrame(res).T
    return out
