def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            b["bookr"] = b["postRebalance_total_value"].shift(-1)/b["postRebalance_total_value"] - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["idx"] = np.arange(len(b))
            for h in (1, 3, 5, 10, 20):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["raw"] = b["debug_info.components.scaled_rise.last_history_value"]
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # coin mean daily return over all windows
    cm = B.groupby("coin")["r1"].mean()
    B["drift1"] = B["coin"].map(cm)
    R = B[B["inreg"] & B["r1"].notna()].copy()
    R["mkt"] = R["pos"] * R["drift1"]
    R["gain"] = R["pos"] * R["r1"]
    R["timing"] = R["gain"] - R["mkt"]
    day = R.groupby("timestamp")[["gain", "mkt", "timing", "bookr", "r1"]].mean()
    out["book_on_regime_days"] = pd.Series({
        "days": len(day), "mean_gain_bps": day["gain"].mean()*1e4,
        "mean_bookr_bps": day["bookr"].mean()*1e4,
        "market_part_bps": day["mkt"].mean()*1e4, "timing_bps": day["timing"].mean()*1e4,
        "t_timing": stats.ttest_1samp(day["timing"], 0).statistic,
        "hold_mean_bps": day["r1"].mean()*1e4, "mean_pos": R["pos"].mean()})
    g = R.groupby("coin").agg(days=("gain", "size"), gain_bps=("gain", "mean"),
                               mkt_bps=("mkt", "mean"), hold_bps=("r1", "mean"), pos=("pos", "mean"),
                               sum_gain=("gain", "sum"))
    g[["gain_bps", "mkt_bps", "hold_bps"]] *= 1e4
    out["by_coin"] = g
    gw = R.groupby("win").agg(days=("gain", "size"), sum_gain=("gain", "sum"), sum_mkt=("mkt", "sum"),
                              hold_bps=("r1", "mean"), pos=("pos", "mean"))
    gw["hold_bps"] *= 1e4
    out["by_window"] = gw
    gy = R.groupby("year").agg(days=("gain", "size"), sum_gain=("gain", "sum"), sum_mkt=("mkt", "sum"), hold_bps=("r1", "mean"))
    out["by_year"] = gy
    # gain by position bucket
    R["posb"] = pd.cut(R["pos"], [-0.01, 0.001, 0.5, 1.0, 1.5, 2.1])
    out["by_pos"] = R.groupby("posb", observed=True).agg(n=("r1", "size"), r1_bps=("r1", "mean"), gain_bps=("gain", "mean"))
    # forward returns by raw scaled rise on grid, horizons
    res = []
    for h in (1, 3, 5, 10, 20):
        G = B[B["inreg"] & (B["idx"] % h == 0) & B[f"f{h}"].notna()].copy()
        mh = B[(B["idx"] % h == 0)].groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(mh)
        G["q"] = pd.qcut(G["raw"].rank(method="first"), 4, labels=False) if G["raw"].notna().sum() > 20 else np.nan
        for q, s in G.groupby("q"):
            res.append({"h": h, "q": q, "n": len(s), "ex_mean": s["ex"].mean(), "t": stats.ttest_1samp(s["ex"], 0).statistic})
        res.append({"h": h, "q": "all", "n": len(G), "ex_mean": G["ex"].mean(), "t": stats.ttest_1samp(G["ex"], 0).statistic})
    out["fwd_by_raw_quartile"] = pd.DataFrame(res)
    # trades concentration
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; T.append(t)
    T = pd.concat(T, ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top5": p.head(5).sum(), "top10": p.head(10).sum(),
                              "win_share": (p > 0).mean(), "median": p.median(),
                              "mean_dur_days": T["duration_minutes"].mean()/1440})
    # regime days: holding regime mean vs all-window drift
    out["regime_vs_all_drift_bps"] = pd.Series({"regime_r1": R["r1"].mean()*1e4, "all_r1": B["r1"].mean()*1e4})
    return out
