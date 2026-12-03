def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    # coin mean daily return over all windows
    rows = []
    allrows = []
    for coin, wins in bars.items():
        cr = []
        for w, b in wins.items():
            c = b["close"].values
            cr.append(pd.Series(c).pct_change().dropna())
        mu = pd.concat(cr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["nxt"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["bnext"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            rng = (b["high"] - b["low"])
            b["ratio"] = rng.rolling(3).mean() / rng.rolling(20).mean() - 1
            b["dayrng"] = rng / rng.rolling(20).mean() - 1
            b["upday"] = (b["close"] > b["open"]).astype(int)
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w; b["mu"] = mu
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["idx"] = np.arange(len(b))
            allrows.append(b)
    A = pd.concat(allrows, ignore_index=True)
    R = A[A["inreg"]].dropna(subset=["bnext"])
    R = R.assign(mkt=R["pos"] * R["mu"])
    # daily book on regime days
    D = R.groupby(["win", "timestamp"]).agg(book=("bnext", "mean"), hold=("nxt", "mean"), mkt=("mkt", "mean"))
    out["book_regime_days"] = pd.Series({"n_days": len(D), "mean_bps": D.book.mean()*1e4, "mkt_part_bps": D.mkt.mean()*1e4,
        "hold_bps": D.hold.mean()*1e4, "t_book": D.book.mean()/D.book.std()*np.sqrt(len(D))})
    out["by_coin"] = R.groupby("coin").agg(n=("bnext", "size"), sum_pct=("bnext", lambda x: x.sum()*100), mean_bps=("bnext", lambda x: x.mean()*1e4),
        inpos=("pos", lambda x: (x.abs() > 1e-6).mean()), hold_bps=("nxt", lambda x: x.mean()*1e4))
    out["by_window"] = R.groupby("win").agg(n=("bnext", "size"), sum_pct=("bnext", lambda x: x.sum()*100), hold_bps=("nxt", lambda x: x.mean()*1e4))
    out["by_year"] = R.groupby("year").agg(n=("bnext", "size"), sum_pct=("bnext", lambda x: x.sum()*100), hold_bps=("nxt", lambda x: x.mean()*1e4))
    # contribution by ret20 sign and in-position
    R2 = R.assign(r20pos=R["ret20"] > 0, inpos=R["pos"].abs() > 1e-6)
    out["book_by_state"] = R2.groupby(["r20pos", "inpos"]).agg(n=("bnext", "size"), sum_pct=("bnext", lambda x: x.sum()*100), nxt_bps=("nxt", lambda x: x.mean()*1e4))
    # forward returns, grid, all choppy calm bars
    res = []
    G = A[A["inreg"]]
    for h in (1, 3, 5, 10):
        g = G[(G["idx"] % h) == 0].dropna(subset=[f"f{h}", "ratio", "ret20"])
        ex = g[f"f{h}"] - g["mu"] * h
        for name, m in [("all", g.index == g.index), ("r20>0", g["ret20"] > 0), ("r20<=0", g["ret20"] <= 0)]:
            gg = g[m]; e = ex[m]
            sl = stats.linregress(gg["ratio"], e) if len(gg) > 10 else None
            wide = e[gg["ratio"] > 0]; narrow = e[gg["ratio"] <= 0]
            res.append({"h": h, "set": name, "n": len(gg), "slope_t": sl.slope/sl.stderr if sl else np.nan,
                "wide_ex_pct": wide.mean()*100, "wide_t": stats.ttest_1samp(wide, 0).statistic if len(wide)>2 else np.nan, "n_wide": len(wide),
                "narrow_ex_pct": narrow.mean()*100, "narrow_t": stats.ttest_1samp(narrow, 0).statistic if len(narrow)>2 else np.nan})
    out["fwd_grid"] = pd.DataFrame(res)
    # ret20 grading alone, h=3 and 5
    res = []
    for h in (3, 5, 10):
        g = G[(G["idx"] % h) == 0].dropna(subset=[f"f{h}", "ret20"])
        ex = g[f"f{h}"] - g["mu"] * h
        q = pd.qcut(g["ret20"], 5, labels=False)
        for k in range(5):
            e = ex[q == k]
            res.append({"h": h, "r20_q": k, "n": len(e), "r20_mean": g["ret20"][q == k].mean(), "ex_pct": e.mean()*100,
                        "t": stats.ttest_1samp(e, 0).statistic})
    out["ret20_quintiles"] = pd.DataFrame(res)
    # trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): T.append(t.assign(coin=coin))
    if T:
        T = pd.concat(T)
        p = T["net_profit_loss_percent"].sort_values(ascending=False)
        out["trades"] = pd.Series({"n": len(T), "sum": p.sum(), "top5": p.head(5).sum(), "top10": p.head(10).sum(),
                                   "win_share": (p > 0).mean(), "median": p.median(), "dur_days_med": T["duration_minutes"].median()/1440})
    return out
