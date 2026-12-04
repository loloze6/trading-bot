def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # regime days, book daily returns
    rows = []
    for c in bars:
        for w in bars[c]:
            b = bars[c][w].copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            d = b.groupby("day").last()
            d["coin_ret_next"] = d["close"].shift(-1)/d["close"]-1
            d["book_ret_next"] = d["postRebalance_total_value"].shift(-1)/d["postRebalance_total_value"]-1
            d["pos"] = d["postRebalance_current_allocation"]
            d["inreg"] = (d["regime_trend"]=="rising")&(d["regime_agitation"]=="calm")
            d["coin"]=c; d["win"]=w; d["year"]=d.index.year
            d["fc"]=d["forecast"]
            d["r5past"]=d["close"]/d["close"].shift(5)-1
            for h in [1,3,5,10,20]:
                d[f"f{h}"]=d["close"].shift(-h)/d["close"]-1
            d["pos_in_win"]=np.arange(len(d))
            rows.append(d.reset_index())
    D = pd.concat(rows, ignore_index=True)
    # coin mean daily return over all windows
    mu = D.groupby("coin")["coin_ret_next"].mean()
    D["mu"]=D["coin"].map(mu)
    R = D[D["inreg"]].dropna(subset=["coin_ret_next","book_ret_next"])
    R = R.assign(mkt=R["pos"]*R["mu"], timing=R["pos"]*(R["coin_ret_next"]-R["mu"]))
    daily = R.groupby("day").agg(book=("book_ret_next","mean"), hold=("coin_ret_next","mean"),
                                 mkt=("mkt","mean"), timing=("timing","mean"), n=("coin","size"))
    out["book_split"] = pd.Series({"days":len(daily),"book_mean_bps":daily.book.mean()*1e4,
        "mkt_part_bps":daily.mkt.mean()*1e4,"timing_part_bps":daily.timing.mean()*1e4,
        "hold_mean_bps":daily.hold.mean()*1e4,
        "book_t":stats.ttest_1samp(daily.book,0).statistic,
        "timing_t":stats.ttest_1samp(daily.timing,0).statistic,
        "book_sharpe":daily.book.mean()/daily.book.std()*np.sqrt(365),
        "hold_sharpe":daily.hold.mean()/daily.hold.std()*np.sqrt(365),
        "mean_pos":R.pos.mean()})
    out["by_coin"] = R.groupby("coin").agg(days=("book_ret_next","size"),book_bps=("book_ret_next",lambda x:x.mean()*1e4),
        sum_book=("book_ret_next","sum"),hold_bps=("coin_ret_next",lambda x:x.mean()*1e4),
        timing_bps=("timing",lambda x:x.mean()*1e4),mean_pos=("pos","mean"))
    out["by_window"] = R.groupby("win").agg(days=("book_ret_next","size"),sum_book=("book_ret_next","sum"),
        hold_bps=("coin_ret_next",lambda x:x.mean()*1e4),timing_bps=("timing",lambda x:x.mean()*1e4))
    out["by_year"] = R.groupby("year").agg(days=("book_ret_next","size"),sum_book=("book_ret_next","sum"),
        hold_bps=("coin_ret_next",lambda x:x.mean()*1e4))
    # concentration: top days share
    s = daily.book.sort_values(ascending=False)
    out["concentration"] = pd.Series({"total_sum":s.sum(),"top10_days_sum":s.head(10).sum(),
        "top20_days_sum":s.head(20).sum(),"worst10_sum":s.tail(10).sum()})
    # forecast quintile (in regime) vs forward returns, minus coin mean at horizon, non-overlap grid per h
    res=[]
    for h in [1,3,5,10,20]:
        g = D[(D["pos_in_win"]%h==0)&D["inreg"]].dropna(subset=[f"f{h}","r5past"]).copy()
        muh = D[D["pos_in_win"]%h==0].groupby("coin")[f"f{h}"].mean()
        g["ex"]=g[f"f{h}"]-g["coin"].map(muh)
        g["q"]=pd.qcut(g["r5past"].rank(method="first"),3,labels=["low","mid","high"])
        for q,gg in g.groupby("q",observed=True):
            res.append({"h":h,"tercile_r5":q,"n":len(gg),"ex_mean_pct":gg.ex.mean()*100,
                        "t":stats.ttest_1samp(gg.ex,0).statistic})
        sl=stats.linregress(g["r5past"],g["ex"])
        res.append({"h":h,"tercile_r5":"slope_t","n":len(g),"ex_mean_pct":sl.slope,"t":sl.slope/sl.stderr})
    out["r5_terciles_by_h"]=pd.DataFrame(res)
    # position held vs next-day excess, by position tercile
    R2=R.copy(); R2["ex"]=R2.coin_ret_next-R2.mu
    R2["pq"]=pd.cut(R2.pos,[-1,0.001,0.5,1,3])
    out["by_pos_bucket"]=R2.groupby("pq",observed=True).agg(n=("ex","size"),ex_bps=("ex",lambda x:x.mean()*1e4),
        raw_bps=("coin_ret_next",lambda x:x.mean()*1e4))
    # trades
    T=[]
    for c in data["trades"]:
        for w in data["trades"][c]:
            t=data["trades"][c][w].copy(); t["coin"]=c; T.append(t)
    T=pd.concat(T,ignore_index=True)
    p=T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"]=pd.Series({"n":len(T),"mean_net":p.mean(),"median_net":p.median(),"win_share":(p>0).mean(),
        "top5_sum":p.head(5).sum(),"total_sum":p.sum(),"mean_days":T.duration_minutes.mean()/1440})
    return out
