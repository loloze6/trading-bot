def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            b["v1"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            for h in (3, 5, 10, 20):
                b[f"r{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["alloc"] = b["postRebalance_current_allocation"]
            b["raw"] = b.get("debug_info.components.updown_vol.last_history_value")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    mu1 = B.groupby("coin")["r1"].mean()
    B["mu1"] = B["coin"].map(mu1)
    for h in (3, 5, 10, 20):
        B[f"mu{h}"] = B["coin"].map(B[B["pos"] % h == 0].groupby("coin")[f"r{h}"].mean())
    R = B[B["inreg"] & B["v1"].notna()].copy()
    R["mkt"] = R["alloc"] * R["mu1"]
    R["timing"] = R["v1"] - R["mkt"]
    # day-level book
    R["day"] = pd.to_datetime(R["timestamp"]).dt.floor("D")
    D = R.groupby("day").agg(book=("v1", "mean"), hold=("r1", "mean"), mkt=("mkt", "mean"), tim=("timing", "mean"))
    def sh(x): return x.mean() / x.std() * np.sqrt(365)
    out["book days decomposition"] = pd.Series({
        "days": len(D), "book mean bps": D.book.mean()*1e4, "mkt part bps": D.mkt.mean()*1e4,
        "timing bps": D.tim.mean()*1e4, "timing t": stats.ttest_1samp(D.tim, 0).statistic,
        "book sharpe": sh(D.book), "hold sharpe": sh(D.hold), "hold mean bps": D.hold.mean()*1e4,
        "mean alloc in regime": R.alloc.mean(), "share in pos": (R.alloc > 0).mean()})
    out["by coin"] = R.groupby("coin").agg(n=("v1", "size"), book_sum=("v1", "sum"), mkt_sum=("mkt", "sum"),
                                           hold_mean_bps=("r1", lambda x: x.mean()*1e4), alloc=("alloc", "mean"))
    out["by window"] = R.groupby("win").agg(n=("v1", "size"), book_sum=("v1", "sum"), hold_sum=("r1", "sum"), mkt_sum=("mkt", "sum"))
    out["by year"] = R.groupby("year").agg(n=("v1", "size"), book_sum=("v1", "sum"), hold_sum=("r1", "sum"), mkt_sum=("mkt", "sum"))
    # forecast buckets vs forward excess at horizons, grid
    res = []
    for h in (1, 3, 5, 10, 20):
        col = "r1" if h == 1 else f"r{h}"
        G = R[(R["pos"] % h == 0) & R[col].notna()].copy()
        G["ex"] = G[col] - G[f"mu{h}"] if h > 1 else G[col] - G["mu1"]
        z = G[G.forecast == 0]["ex"]; p = G[G.forecast > 0]["ex"]
        hi = G[G.forecast > G[G.forecast > 0].forecast.median()]["ex"]
        rr = G.dropna(subset=["raw"])
        sp = stats.spearmanr(rr["raw"], rr["ex"]) if len(rr) > 10 else (np.nan, np.nan)
        res.append({"h": h, "n0": len(z), "ex0 %": z.mean()*100, "npos": len(p), "expos %": p.mean()*100,
                    "exhigh %": hi.mean()*100, "welch pos-0": stats.ttest_ind(p, z, equal_var=False).statistic,
                    "spearman raw": sp[0], "sp p": sp[1], "ex all %": G.ex.mean()*100,
                    "t all": stats.ttest_1samp(G.ex, 0).statistic})
    out["horizons in regime"] = pd.DataFrame(res)
    # top trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()], ignore_index=True)
    s = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(T), "sum": s.sum(), "top5 sum": s.head(5).sum(), "top10 sum": s.head(10).sum(),
                               "win share": (s > 0).mean(), "median": s.median()})
    # raw ratio quintiles in regime, 10d grid excess
    G = R[(R.pos % 10 == 0) & R.r10.notna()].dropna(subset=["raw"]).copy()
    G["ex"] = G.r10 - G.mu10
    G["q"] = pd.qcut(G.raw, 5, labels=False, duplicates="drop")
    out["raw ratio quintiles 10d"] = G.groupby("q").agg(n=("ex", "size"), raw=("raw", "mean"), ex_mean=("ex", "mean"), r10=("r10", "mean"))
    # prior 20d return quintiles (path) vs 10d excess
    B["p20"] = B.groupby(["coin", "win"])["close"].transform(lambda x: x / x.shift(20) - 1)
    G2 = B[B.inreg & (B.pos % 10 == 0) & B.r10.notna() & B.p20.notna()].copy()
    G2["ex"] = G2.r10 - G2.mu10
    G2["q"] = pd.qcut(G2.p20, 5, labels=False)
    out["prior 20d quintiles 10d"] = G2.groupby("q").agg(n=("ex", "size"), p20=("p20", "mean"), ex=("ex", "mean"))
    return out
