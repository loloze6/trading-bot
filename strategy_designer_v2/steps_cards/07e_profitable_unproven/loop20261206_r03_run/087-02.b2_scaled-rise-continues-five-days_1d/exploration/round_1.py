def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]; trades=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].values
            d=pd.DataFrame({"coin":coin,"w":w,"year":pd.to_datetime(b["timestamp"]).dt.year,
                "inreg":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated"),
                "trend":b["regime_trend"],"agit":b["regime_agitation"],
                "pos":b["postRebalance_current_allocation"].fillna(0),
                "fc":b["forecast"].fillna(0)})
            pv=b["postRebalance_total_value"].values
            d["bookret"]=np.r_[pv[1:]/pv[:-1]-1,np.nan]  # value change over next bar approx
            d["r1"]=np.r_[c[1:]/c[:-1]-1,np.nan]
            for h in [1,3,5,10,20]:
                d[f"f{h}"]=np.r_[c[h:]/c[:-h]-1,[np.nan]*h] if len(c)>h else np.nan
            r3=pd.Series(c).pct_change(3); sd=pd.Series(c).pct_change().rolling(30).std()
            d["push"]=(r3/sd).values
            d["r10"]=pd.Series(c).pct_change(10).values
            d["r20"]=pd.Series(c).pct_change(20).values
            d["pos_in_w"]=np.arange(len(d))
            rows.append(d)
        for w,t in data["trades"][coin].items():
            t=t.copy(); t["coin"]=coin; t["w"]=w; trades.append(t)
    D=pd.concat(rows,ignore_index=True)
    T=pd.concat(trades,ignore_index=True)
    out={}
    # coin mean daily return over all windows
    cm=D.groupby("coin")["r1"].mean()
    D["cm"]=D["coin"].map(cm)
    R=D[D.inreg & D.r1.notna()].copy()
    R["gain"]=R.pos*R.r1; R["mkt"]=R.pos*R.cm
    # book daily: date via coin? use w+pos index not available across coins; approximate per coin-day stats
    out["coin_contrib"]=R.groupby("coin").agg(days=("gain","size"),inpos=("pos",lambda x:(x>0).mean()),
        sumgain=("gain","sum"),meangain_bps=("gain",lambda x:x.mean()*1e4),mkt_bps=("mkt",lambda x:x.mean()*1e4),
        hold_bps=("r1",lambda x:x.mean()*1e4))
    out["by_year"]=R.groupby("year").agg(days=("gain","size"),sumgain=("gain","sum"),
        hold_bps=("r1",lambda x:x.mean()*1e4),gain_bps=("gain",lambda x:x.mean()*1e4))
    out["by_window"]=R.groupby("w").agg(days=("gain","size"),sumgain=("gain","sum"),hold_sum=("r1","sum"))
    out["total"]=pd.Series({"sumgain":R.gain.sum(),"mkt_part":R.mkt.sum(),"timing":R.gain.sum()-R.mkt.sum(),
        "mean_pos":R.pos.mean()})
    # top day concentration
    g=R.gain.sort_values(ascending=False)
    out["top_days"]=pd.Series({"top10_sum":g.head(10).sum(),"top30_sum":g.head(30).sum(),"all":g.sum(),"n":len(g)})
    # trades
    Tr=T.copy()
    out["trades"]=Tr.groupby("coin").agg(n=("net_profit_loss_percent","size"),mean=("net_profit_loss_percent","mean"),
        sum=("net_profit_loss_percent","sum"),win=("net_profit_loss_percent",lambda x:(x>0).mean()),
        dur_d=("duration_minutes",lambda x:x.mean()/1440))
    s=Tr.net_profit_loss_percent.sort_values(ascending=False)
    out["trade_conc"]=pd.Series({"n":len(s),"sum":s.sum(),"top5":s.head(5).sum(),"top10":s.head(10).sum()})
    # horizons: non-overlap grid per h, in regime, push>0, excess vs coin mean h-return, binned by push
    res=[]
    for h in [1,3,5,10,20]:
        G=D[(D.pos_in_w%h==0)]
        mh=G.groupby("coin")[f"f{h}"].mean()
        G=G[G.inreg & G[f"f{h}"].notna() & G.push.notna()].copy()
        G["ex"]=G[f"f{h}"]-G.coin.map(mh)
        G["q"]=pd.qcut(G.push,4,labels=False)
        for q,gg in G.groupby("q"):
            res.append({"h":h,"q":q,"n":len(gg),"push_mean":gg.push.mean(),"ex_mean%":gg.ex.mean()*100,
                        "t":stats.ttest_1samp(gg.ex,0).statistic})
        cc=stats.spearmanr(G.push,G.ex)
        res.append({"h":h,"q":"rho","n":len(G),"push_mean":cc.correlation,"ex_mean%":np.nan,"t":cc.pvalue})
    out["horizon_push"]=pd.DataFrame(res)
    # longer trend states: excess by prior 20d return quartile, h=5 and 10
    res=[]
    for h in [5,10]:
        G=D[(D.pos_in_w%h==0)]
        mh=G.groupby("coin")[f"f{h}"].mean()
        G=G[G.inreg & G[f"f{h}"].notna() & G.r20.notna()].copy()
        G["ex"]=G[f"f{h}"]-G.coin.map(mh)
        G["q"]=pd.qcut(G.r20,4,labels=False)
        for q,gg in G.groupby("q"):
            res.append({"h":h,"q":q,"n":len(gg),"r20":gg.r20.mean(),"ex%":gg.ex.mean()*100,"t":stats.ttest_1samp(gg.ex,0).statistic})
    out["r20_quart"]=pd.DataFrame(res)
    return out
