def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    col = "debug_info.components.scaled_rise.last_history_value"
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["idx"] = np.arange(len(b))
            for h in (1, 3, 5, 10, 20):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            dr = b["close"].pct_change()
            b["raw"] = (b["close"] / b["close"].shift(5) - 1) / dr.rolling(60, min_periods=30).std()
            b["upshare20"] = (dr > 0).astype(float).where(dr.notna()).rolling(20).mean()
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["ret60"] = b["close"] / b["close"].shift(60) - 1
            b["has_dbg"] = col in b.columns
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    cm = B.groupby("coin")["r1"].mean()
    B["drift1"] = B["coin"].map(cm)
    R = B[B["inreg"] & B["r1"].notna()].copy()
    R["mkt"] = R["pos"] * R["drift1"]
    R["gain"] = R["pos"] * R["r1"]
    R["timing"] = R["gain"] - R["mkt"]
    day = R.groupby("timestamp")[["gain", "mkt", "timing", "r1"]].mean()
    out["book_on_regime_days"] = pd.Series({
        "days": len(day), "mean_gain_bps": day["gain"].mean()*1e4,
        "market_part_bps": day["mkt"].mean()*1e4, "timing_bps": day["timing"].mean()*1e4,
        "t_timing": stats.ttest_1samp(day["timing"], 0).statistic,
        "t_gain": stats.ttest_1samp(day["gain"], 0).statistic,
        "hold_regime_bps": day["r1"].mean()*1e4,
        "drift_all_bps": B["r1"].mean()*1e4, "mean_pos": R["pos"].mean(),
        "share_pos_gt0": (R["pos"] > 0.001).mean(),
        "corr_pos_r1": R[["pos", "r1"]].corr().iloc[0, 1]})
    g = R.groupby("coin").agg(days=("gain", "size"), gain_bps=("gain", "mean"),
                               mkt_bps=("mkt", "mean"), hold_bps=("r1", "mean"), pos=("pos", "mean"),
                               sum_gain=("gain", "sum"))
    g[["gain_bps", "mkt_bps", "hold_bps"]] *= 1e4
    out["by_coin"] = g
    gw = R.groupby("win").agg(days=("gain", "size"), sum_gain=("gain", "sum"), sum_mkt=("mkt", "sum"),
                              hold_bps=("r1", "mean"), pos=("pos", "mean"))
    gw["hold_bps"] *= 1e4
    out["by_window"] = gw
    out["by_year"] = R.groupby("year").agg(days=("gain", "size"), sum_gain=("gain", "sum"), sum_mkt=("mkt", "sum"))
    R["posb"] = pd.cut(R["pos"], [-0.01, 0.001, 0.5, 1.0, 1.5, 2.1])
    out["by_pos"] = R.groupby("posb", observed=True).agg(n=("r1", "size"), r1_bps=("r1", "mean"), gain_bps=("gain", "mean"))
    res = []
    for feat in ("raw", "upshare20", "ret20", "ret60"):
        for h in (1, 5, 10, 20):
            G = B[B["inreg"] & (B["idx"] % h == 0) & B[f"f{h}"].notna() & B[feat].notna()].copy()
            mh = B[(B["idx"] % h == 0)].groupby("coin")[f"f{h}"].mean()
            G["ex"] = G[f"f{h}"] - G["coin"].map(mh)
            if len(G) < 40:
                continue
            G["q"] = pd.qcut(G[feat].rank(method="first"), 3, labels=False)
            m = G.groupby("q")["ex"].agg(["mean", "size"])
            lo, hi = G[G.q == 0]["ex"], G[G.q == 2]["ex"]
            res.append({"feat": feat, "h": h, "n": len(G), "ex_q0": m["mean"].iloc[0], "ex_q1": m["mean"].iloc[1],
                        "ex_q2": m["mean"].iloc[2], "t_q2_minus_q0": stats.ttest_ind(hi, lo, equal_var=False).statistic,
                        "ex_all": G["ex"].mean(), "t_all": stats.ttest_1samp(G["ex"], 0).statistic})
    out["fwd_by_feature_tercile"] = pd.DataFrame(res)
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; T.append(t)
    T = pd.concat(T, ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top5": p.head(5).sum(), "top10": p.head(10).sum(),
                              "win_share": (p > 0).mean(), "median": p.median(),
                              "mean_dur_days": T["duration_minutes"].mean()/1440})
    return out
