def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []   # per coin-day of regime
    cases = []  # per bar for horizon analysis
    for coin, wins in data["bars"].items():
        # coin mean h-return over all windows (non-overlapping)
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            v = b["postRebalance_total_value"]
            b["bret_next"] = v.shift(-1) / v - 1
            b["cret_next"] = b["close"].shift(-1) / b["close"] - 1
            b["ret10"] = b["close"] / b["close"].shift(10) - 1
            d = b["close"].diff().abs().rolling(10).sum()
            b["er"] = (b["close"] - b["close"].shift(10)).abs() / d
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            for h in [1, 3, 5, 10, 20]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    cm = B.groupby("coin")["cret_next"].mean()
    B["drift"] = B["coin"].map(cm)
    R = B[B["inreg"]].dropna(subset=["bret_next"]).copy()
    R["market_part"] = R["pos"] * R["drift"]
    day = R.groupby("timestamp").agg(book=("bret_next", "mean"), hold=("cret_next", "mean"), mkt=("market_part", "mean"), n=("coin", "size"))
    out["book_days"] = pd.Series({"days": len(day), "book_mean_bps": day.book.mean()*1e4, "hold_mean_bps": day.hold.mean()*1e4,
        "market_part_bps": day.mkt.mean()*1e4, "timing_bps": (day.book.mean()-day.mkt.mean())*1e4,
        "book_t": stats.ttest_1samp(day.book, 0).statistic, "sharpe": day.book.mean()/day.book.std()*np.sqrt(365),
        "hold_sharpe": day.hold.mean()/day.hold.std()*np.sqrt(365), "share_in_pos": (R.pos > 0).mean()})
    out["by_coin"] = R.groupby("coin").agg(coindays=("pos", "size"), inpos=("pos", lambda x: (x > 0).mean()),
        book_sum=("bret_next", "sum"), hold_mean_bps=("cret_next", lambda x: x.mean()*1e4), mkt_sum=("market_part", "sum"))
    out["by_year"] = R.groupby("year").agg(coindays=("pos", "size"), book_sum=("bret_next", "sum"), hold_mean_bps=("cret_next", lambda x: x.mean()*1e4), mkt_sum=("market_part","sum"))
    out["by_window"] = R.groupby("win").agg(coindays=("pos", "size"), book_sum=("bret_next", "sum"), hold_mean_bps=("cret_next", lambda x: x.mean()*1e4))
    # in regime: position vs not, next-day coin return
    R["held"] = R.pos > 0
    out["inpos_vs_flat_nextday"] = R.groupby("held")["cret_next"].agg(["count", "mean", "std"])
    out["inpos_vs_flat_t"] = stats.ttest_ind(R[R.held].cret_next.dropna(), R[~R.held].cret_next.dropna(), equal_var=False).statistic
    # horizons, on in-regime bars, grid per window per h
    res = []
    for h in [1, 3, 5, 10, 20]:
        g = B[(B["i"] % h == 0) & B["inreg"]].dropna(subset=[f"f{h}", "ret10", "er"]).copy()
        mh = B[B["i"] % h == 0].groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(mh)
        up = g[g.ret10 > 0]; dn = g[g.ret10 <= 0]
        s1 = stats.linregress(up.er, up.ex)
        s2 = stats.linregress(up.ret10, up.ex)
        res.append({"h": h, "n_up": len(up), "n_dn": len(dn), "ex_up_%": up.ex.mean()*100, "ex_dn_%": dn.ex.mean()*100,
                    "t_up_vs_dn": stats.ttest_ind(up.ex, dn.ex, equal_var=False).statistic,
                    "t_up_mean": stats.ttest_1samp(up.ex, 0).statistic,
                    "er_slope_t": s1.slope/s1.stderr, "ret10_slope_t": s2.slope/s2.stderr})
    out["horizons"] = pd.DataFrame(res)
    # 5d grid: quintiles of ret10 within regime (all signs)
    g = B[(B["i"] % 5 == 0) & B["inreg"]].dropna(subset=["f5", "ret10", "er"]).copy()
    m5 = B[B["i"] % 5 == 0].groupby("coin")["f5"].mean()
    g["ex"] = g["f5"] - g["coin"].map(m5)
    g["q10"] = pd.qcut(g.ret10, 5, labels=False)
    out["ret10_quintile_5d"] = g.groupby("q10").agg(n=("ex", "size"), ret10=("ret10", "mean"), ex_pct=("ex", lambda x: x.mean()*100), er=("er", "mean"))
    g["qer"] = pd.qcut(g.er, 5, labels=False)
    out["er_quintile_5d_allsigns"] = g.groupby("qer").agg(n=("ex", "size"), ex_pct=("ex", lambda x: x.mean()*100), ret10=("ret10", "mean"))
    # trades concentration
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()], ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(T), "sum": p.sum(), "top5_sum": p.head(5).sum(), "top10_sum": p.head(10).sum(), "win_share": (p > 0).mean(), "median": p.median()})
    return out
