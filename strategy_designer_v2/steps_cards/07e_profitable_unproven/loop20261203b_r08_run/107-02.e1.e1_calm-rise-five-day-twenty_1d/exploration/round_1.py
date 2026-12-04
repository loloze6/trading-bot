def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    rows = []
    for coin in bars:
        allret = []
        for w, b in bars[coin].items():
            c = b["close"].values
            allret.append(pd.Series(c).pct_change().dropna().values)
        mu = np.concatenate(allret).mean()
        for w, b in bars[coin].items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            nxt = c.shift(-1)/c - 1
            pos = b["postRebalance_current_allocation"].astype(float)
            bv = b["postRebalance_total_value"].astype(float)
            tv = b["total_portfolio_value"].astype(float)
            bookr = tv.shift(-1)/bv - 1  # next bar value vs post-trade value
            bookr_full = tv.shift(-1)/tv - 1
            reg = (b["regime_trend"]=="rising") & (b["regime_agitation"]=="calm")
            ts = pd.to_datetime(b["timestamp"])
            r5 = c/c.shift(5)-1
            up = (c.diff()>0).astype(float)
            upshare20 = up.rolling(20).mean()
            upshare10 = up.rolling(10).mean()
            r20p = c/c.shift(20)-1
            df = pd.DataFrame({"coin":coin,"w":w,"year":ts.dt.year,"reg":reg,"pos":pos,
                               "nxt":nxt,"book":bookr_full,"mu":mu,"fc":b["forecast"].astype(float),
                               "r5":r5,"up20":upshare20,"up10":upshare10,"r20p":r20p,"i":np.arange(len(b))})
            for h in [1,5,10,20]:
                df[f"f{h}"] = c.shift(-h)/c - 1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.reg & D.book.notna()].copy()
    R["contrib"] = R.book
    R["drift"] = R.pos*R.mu
    out["overall"] = pd.Series({"regime_days":len(R),"mean_book_bps":R.book.mean()*1e4,
        "drift_part_bps":R.drift.mean()*1e4,"timing_bps":(R.book.mean()-R.drift.mean())*1e4,
        "mean_pos":R.pos.mean(),"hold_mean_bps":R.nxt.mean()*1e4,"coin_mu_bps":R.mu.mean()*1e4,
        "t_book":stats.ttest_1samp(R.book,0).statistic})
    g = lambda k: R.groupby(k).agg(n=("book","size"),book_bps=("book",lambda x:x.mean()*1e4),
        sum_book=("book","sum"),hold_bps=("nxt",lambda x:x.mean()*1e4),pos=("pos","mean"),
        drift_bps=("drift",lambda x:x.mean()*1e4))
    out["by_coin"] = g("coin"); out["by_window"] = g("w"); out["by_year"] = g("year")
    s = R.book.sort_values(ascending=False)
    out["concentration"] = pd.Series({"total_sum":s.sum(),"top10_days_sum":s.head(10).sum(),
        "top20_days_sum":s.head(20).sum(),"bottom10_sum":s.tail(10).sum()})
    # trades
    tr = []
    for coin in data["trades"]:
        for w,t in data["trades"][coin].items():
            if len(t): tr.append(t.assign(coin=coin))
    if tr:
        T = pd.concat(tr); p = T["net_profit_loss_percent"].astype(float).sort_values(ascending=False)
        out["trades"] = pd.Series({"n":len(p),"mean":p.mean(),"median":p.median(),"win":(p>0).mean(),
            "top5_sum":p.head(5).sum(),"all_sum":p.sum(),"dur_days_med":T["duration_minutes"].median()/1440})
    # graded forward returns, non-overlapping grids, rising calm
    res = []
    for h in [1,5,10,20]:
        G = D[(D.i % h == 0) & D.reg & D[f"f{h}"].notna()].copy()
        mu_h = D[(D.i % h==0) & D[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G.coin.map(mu_h)
        for var in ["r5","up20","up10","r20p","fc"]:
            x = G[[var,"ex"]].dropna()
            if len(x)>10:
                sl = stats.linregress(x[var],x["ex"])
                res.append({"h":h,"var":var,"n":len(x),"slope":sl.slope,"t":sl.slope/sl.stderr,
                            "corr":sl.rvalue})
    out["graded"] = pd.DataFrame(res)
    # buckets on 20 grid
    G = D[(D.i%20==0) & D.reg & D.f20.notna()].copy()
    G["q_r5"] = pd.qcut(G.r5, 4, labels=False, duplicates="drop")
    G["q_up20"] = pd.qcut(G.up20.rank(method="first"), 4, labels=False)
    out["q_r5_f20"] = G.groupby("q_r5").agg(n=("f20","size"),f20=("f20","mean"),r5=("r5","mean"))
    out["q_up20_f20"] = G.groupby("q_up20").agg(n=("f20","size"),f20=("f20","mean"),up=("up20","mean"),r20p=("r20p","mean"))
    G5 = D[(D.i%5==0) & D.reg & D.f5.notna()].copy()
    G5["q_up20"] = pd.qcut(G5.up20.rank(method="first"),4,labels=False)
    out["q_up20_f5"] = G5.groupby("q_up20").agg(n=("f5","size"),f5=("f5","mean"),up=("up20","mean"))
    # book by whether in position and position size quartile
    R["inpos"] = R.pos>0.01
    out["inpos"] = R.groupby("inpos").agg(n=("book","size"),book_bps=("book",lambda x:x.mean()*1e4),hold_bps=("nxt",lambda x:x.mean()*1e4))
    return out
