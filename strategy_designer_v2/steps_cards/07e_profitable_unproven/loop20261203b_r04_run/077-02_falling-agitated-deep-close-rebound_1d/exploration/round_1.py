def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            d = df.reset_index(drop=True).copy()
            d["coin"] = coin; d["win"] = w
            d["r1"] = d["close"].shift(-1) / d["close"] - 1
            for h in [1, 2, 3, 5, 10]:
                d[f"f{h}"] = d["close"].shift(-h) / d["close"] - 1
            d["pos"] = np.arange(len(d))
            d["inreg"] = (d["regime_trend"] == "falling") & (d["regime_agitation"] == "agitated")
            d["gain"] = d["postRebalance_current_allocation"] * d["r1"]
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    cmean1 = A.groupby("coin")["r1"].mean()
    A["drift_part"] = A["postRebalance_current_allocation"] * A["coin"].map(cmean1)
    R = A[A["inreg"] & A["r1"].notna()]
    out = {}
    out["by_coin"] = R.groupby("coin").agg(n=("gain", "size"), gain_sum=("gain", "sum"),
        gain_mean_bps=("gain", lambda x: x.mean()*1e4), drift_bps=("drift_part", lambda x: x.mean()*1e4),
        coin_r1_inreg_bps=("r1", lambda x: x.mean()*1e4), alloc=("postRebalance_current_allocation", "mean"))
    out["by_window"] = R.groupby("win").agg(n=("gain", "size"), gain_sum=("gain", "sum"),
        coin_r1_bps=("r1", lambda x: x.mean()*1e4), ncoins=("coin", "nunique"))
    R2 = R.copy(); R2["year"] = pd.to_datetime(R2["timestamp"]).dt.year
    out["by_year"] = R2.groupby("year").agg(n=("gain", "size"), gain_sum=("gain", "sum"), coin_r1_bps=("r1", lambda x: x.mean()*1e4))
    tot = R["gain"].sum()
    g = R["gain"].sort_values(ascending=False)
    out["top_days_share"] = pd.Series({"total": tot, "top10_sum": g.head(10).sum(), "top30_sum": g.head(30).sum(),
        "drift_part_sum": R["drift_part"].sum(), "timing_sum": tot - R["drift_part"].sum(),
        "coin_r1_inreg_mean_bps": R["r1"].mean()*1e4, "coin_r1_all_mean_bps": A["r1"].mean()*1e4,
        "t_coin_r1_inreg": stats.ttest_1samp(R["r1"], 0).statistic})
    # horizon tests on grid
    res = []
    for h in [1, 2, 3, 5, 10]:
        cm = A[A["pos"] % h == 0].groupby("coin")[f"f{h}"].mean()
        G = A[(A["pos"] % h == 0) & A["inreg"] & A[f"f{h}"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(cm)
        G = G[G["forecast"] > 0]
        sl = stats.linregress(G["forecast"], G["ex"])
        res.append({"h": h, "n": len(G), "slope": sl.slope, "t": sl.slope/sl.stderr,
                    "mean_raw": G[f"f{h}"].mean(), "t_raw": stats.ttest_1samp(G[f"f{h}"], 0).statistic,
                    "mean_ex": G["ex"].mean(), "t_ex": stats.ttest_1samp(G["ex"], 0).statistic})
    out["horizons"] = pd.DataFrame(res)
    # forecast quintiles on 3d grid, and 1-day
    for h in [1, 3]:
        cm = A[A["pos"] % h == 0].groupby("coin")[f"f{h}"].mean()
        G = A[(A["pos"] % h == 0) & A["inreg"] & A[f"f{h}"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(cm)
        G["q"] = pd.qcut(G["forecast"].rank(method="first"), 5, labels=False)
        out[f"quint_h{h}"] = G.groupby("q").agg(n=("ex", "size"), fc=("forecast", "mean"),
            raw=(f"f{h}", "mean"), ex=("ex", "mean"), t=("ex", lambda x: stats.ttest_1samp(x, 0).statistic))
    # day's own move: rebound after down day vs up day in regime (situation other)
    R3 = R.copy(); R3["r0"] = R3["close"]/R3["open"] - 1
    R3["q0"] = pd.qcut(R3["r0"], 5, labels=False)
    out["by_today_move"] = R3.groupby("q0").agg(n=("r1", "size"), r0=("r0", "mean"), next=("r1", "mean"),
        t=("r1", lambda x: stats.ttest_1samp(x, 0).statistic), gain=("gain", "sum"))
    return out
