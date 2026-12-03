def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            r=b["close"].shift(-1)/b["close"]-1
            allr.append(r)
        mr=pd.concat(allr).mean()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            df=pd.DataFrame({"coin":coin,"w":w,"i":np.arange(len(b)),
                "ts":pd.to_datetime(b["timestamp"]),"close":b["close"],
                "pos":b["postRebalance_current_allocation"].fillna(0),
                "fc":b["forecast"].fillna(0),
                "raw":b.get("debug_info.components.scaled_5d_move.last_history_value"),
                "inr":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")})
            df["r1"]=df["close"].shift(-1)/df["close"]-1
            for h in [1,3,5,10,20]:
                df[f"f{h}"]=df["close"].shift(-h)/df["close"]-1
            df["r5past"]=df["close"]/df["close"].shift(5)-1
            df["mr"]=mr
            rows.append(df)
    d=pd.concat(rows,ignore_index=True)
    R=d[d.inr].dropna(subset=["r1"]).copy()
    R["g"]=R.pos*R.r1; R["mkt"]=R.pos*R.mr; R["tim"]=R.g-R.mkt
    R["side"]=np.sign(R.pos)
    out={}
    out["split_all"]=pd.Series({"gain_bps":R.g.mean()*1e4,"mkt_bps":R.mkt.mean()*1e4,"timing_bps":R.tim.mean()*1e4,"t_timing":stats.ttest_1samp(R.tim,0).statistic,"n":len(R),"mean_pos":R.pos.mean(),"share_long":(R.pos>0).mean(),"share_short":(R.pos<0).mean()})
    out["by_side"]=R.groupby("side").agg(n=("g","size"),gain_bps=("g",lambda x:x.mean()*1e4),sum_gain=("g","sum"),timing_sum=("tim","sum"),mkt_sum=("mkt","sum"),coin_r1_bps=("r1",lambda x:x.mean()*1e4))
    out["by_coin"]=R.groupby("coin").agg(n=("g","size"),sum_gain=("g","sum"),mkt_sum=("mkt","sum"),timing_sum=("tim","sum"),coin_r1_bps=("r1",lambda x:x.mean()*1e4),mr_bps=("mr",lambda x:x.mean()*1e4))
    out["by_window"]=R.groupby("w").agg(n=("g","size"),sum_gain=("g","sum"),mkt_sum=("mkt","sum"),timing_sum=("tim","sum"),coin_r1_bps=("r1",lambda x:x.mean()*1e4))
    R["yr"]=R.ts.dt.year
    out["by_year"]=R.groupby("yr").agg(n=("g","size"),sum_gain=("g","sum"),mkt_sum=("mkt","sum"),timing_sum=("tim","sum"))
    # top contributions
    s=R.g.sort_values(ascending=False)
    out["concentration"]=pd.Series({"total":R.g.sum(),"top10days":s.head(10).sum(),"top30":s.head(30).sum(),"bottom30":s.tail(30).sum()})
    # horizon sweep: in-regime grid, forecast-sign and raw slope
    res=[]
    for h in [1,3,5,10,20]:
        gs=[]
        for (c,w),g in d.groupby(["coin","w"]):
            gg=g[g.i%h==0]
            gs.append(gg)
        G=pd.concat(gs); G=G[G.inr].dropna(subset=[f"f{h}","r5past"])
        # drift per coin: mean h-return over grid all windows
        dr=pd.concat(gs).groupby("coin")[f"f{h}"].mean()
        G["ex"]=G[f"f{h}"]-G.coin.map(dr)
        x=G["fc"]
        sl=stats.linregress(x,G.ex) if x.std()>0 else None
        up=G[G.r5past>0].ex; dn=G[G.r5past<=0].ex
        res.append({"h":h,"n":len(G),"slope_t_fc":(sl.slope/sl.stderr) if sl else np.nan,
            "ex_after_up_pct":up.mean()*100,"t_up":stats.ttest_1samp(up,0).statistic,"n_up":len(up),
            "ex_after_dn_pct":dn.mean()*100,"t_dn":stats.ttest_1samp(dn,0).statistic,"n_dn":len(dn),
            "raw_in_regime_pct":G[f"f{h}"].mean()*100,"t_raw":stats.ttest_1samp(G[f"f{h}"],0).statistic})
    out["horizon"]=pd.DataFrame(res)
    # quintiles of past 5d swing-scaled move (fc) on 10d grid
    gs=[g[g.i%10==0] for _,g in d.groupby(["coin","w"])]
    G=pd.concat(gs); G=G[G.inr].dropna(subset=["f10"])
    G["q"]=pd.qcut(G.fc.rank(method="first"),5,labels=False)
    out["q_fc_10d"]=G.groupby("q").agg(n=("f10","size"),fc=("fc","mean"),f10_pct=("f10",lambda x:x.mean()*100),f5_pct=("f5",lambda x:x.mean()*100),f20_pct=("f20",lambda x:x.mean()*100))
    out["coin_mean_daily_bps_all"]=d.groupby("coin").r1.mean()*1e4
    out["coin_r1_in_regime_bps"]=d[d.inr].groupby("coin").r1.mean()*1e4
    return out
