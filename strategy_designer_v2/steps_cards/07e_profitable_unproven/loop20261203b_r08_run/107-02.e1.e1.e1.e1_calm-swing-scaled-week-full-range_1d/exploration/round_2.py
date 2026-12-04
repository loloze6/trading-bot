def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.copy().reset_index(drop=True)
            d["coin"] = coin; d["win"] = w
            d["year"] = pd.to_datetime(d["timestamp"]).dt.year
            d["pos"] = d["postRebalance_current_allocation"].fillna(0).astype(float)
            d["r1"] = d["close"].shift(-1) / d["close"] - 1
            d["bkfull"] = d["total_portfolio_value"].shift(-1) / d["total_portfolio_value"] - 1
            d["inreg"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            lr = d["close"].pct_change()
            d["raw"] = (d["close"] / d["close"].shift(5) - 1) / (lr.rolling(60, min_periods=40).std() * np.sqrt(5))
            d["up20"] = (lr > 0).astype(float).rolling(20, min_periods=20).mean()
            d["ret20"] = d["close"] / d["close"].shift(20) - 1
            d["idx"] = np.arange(len(d))
            for h in [1, 3, 5, 10, 20]:
                d[f"f{h}"] = d["close"].shift(-h) / d["close"] - 1
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    cm = A.groupby("coin")["r1"].mean()
    A["cm1"] = A["coin"].map(cm)
    R = A[A["inreg"] & A["bkfull"].notna()].copy()
    R["mkt"] = R["pos"] * R["cm1"]
    R["timing"] = R["pos"] * (R["r1"] - R["cm1"])
    daily = R.groupby("timestamp").agg(book=("bkfull", "mean"), hold=("r1", "mean"),
                                       mkt=("mkt", "mean"), timing=("timing", "mean"))
    out["decomp_bps"] = (daily.mean() * 1e4).round(2)
    out["timing_t"] = round(float(daily["timing"].mean() / daily["timing"].std() * np.sqrt(len(daily))), 2)
    out["book_t"] = round(float(daily["book"].mean() / daily["book"].std() * np.sqrt(len(daily))), 2)
    out["regime_r1_excess_bps"] = round(float((R["r1"] - R["cm1"]).mean() * 1e4), 2)
    out["mean_pos_in_regime"] = round(float(R["pos"].mean()), 3)
    by = lambda k: R.groupby(k).agg(n=("bkfull", "size"), book_sum=("bkfull", "sum"),
                                     hold_sum=("r1", "sum"), mean_pos=("pos", "mean")).round(3)
    out["by_coin"] = by("coin")
    out["by_win"] = by("win")
    out["by_year"] = by("year")
    s = daily["book"].sort_values(ascending=False)
    out["top10_days_share"] = round(float(s.head(10).sum() / s.sum()), 3)
    out["n_days"] = int(len(s))
    res = []
    for h in [1, 3, 5, 10, 20]:
        cmh = {c: A[(A["coin"] == c) & (A["idx"] % h == 0)][f"f{h}"].mean() for c in A["coin"].unique()}
        G = A[(A["idx"] % h == 0) & A["inreg"] & A[f"f{h}"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(cmh)
        p = G[G["forecast"] > 0]["ex"]; z = G[G["forecast"] <= 0]["ex"]
        rr = G.dropna(subset=["raw"])
        sl2 = stats.linregress(rr["raw"], rr["ex"])
        uu = G.dropna(subset=["up20"])
        sl3 = stats.linregress(uu["up20"], uu["ex"])
        res.append({"h": h, "n": len(G), "mean_fwd": G[f"f{h}"].mean(), "mean_ex": G["ex"].mean(),
                    "t_ex": stats.ttest_1samp(G["ex"], 0).statistic,
                    "ex_fc>0": p.mean(), "ex_fc0": z.mean(),
                    "welch": stats.ttest_ind(p, z, equal_var=False).statistic,
                    "t_raw": sl2.slope / sl2.stderr, "t_up20": sl3.slope / sl3.stderr})
    out["horizons"] = pd.DataFrame(res).round(4)
    for h in [5, 10]:
        G = A[(A["idx"] % h == 0) & A["inreg"] & A[f"f{h}"].notna() & A["raw"].notna()].copy()
        G["q"] = pd.qcut(G["raw"], 5, labels=False, duplicates="drop")
        out[f"raw_q_f{h}"] = G.groupby("q").agg(n=(f"f{h}", "size"), raw=("raw", "mean"), fwd=(f"f{h}", "mean")).round(4)
        G["u"] = pd.qcut(G["up20"], 4, labels=False, duplicates="drop")
        out[f"up20_q_f{h}"] = G.groupby("u").agg(n=(f"f{h}", "size"), up=("up20", "mean"), r20=("ret20","mean"), fwd=(f"f{h}", "mean")).round(4)
    R["fcb"] = pd.cut(R["forecast"], [-0.1, 0.001, 5, 10, 20.1])
    out["daily_by_fc"] = R.groupby("fcb", observed=True).agg(n=("r1", "size"), r1_bps=("r1", lambda x: x.mean()*1e4),
                                                              book_bps=("bkfull", lambda x: x.mean()*1e4)).round(2)
    R["held"] = R["pos"].abs() > 1e-6
    out["held_vs_not"] = R.groupby("held").agg(n=("r1", "size"), r1_bps=("r1", lambda x: x.mean()*1e4),
                                               book_bps=("bkfull", lambda x: x.mean()*1e4)).round(2)
    A["blk"] = (A["inreg"] != A.groupby(["coin", "win"])["inreg"].shift()).cumsum()
    A["age"] = A.groupby("blk").cumcount()
    Q = A[A["inreg"] & A["r1"].notna()].copy()
    Q["ageb"] = pd.cut(Q["age"], [-1, 10, 30, 60, 1000])
    out["r1_by_age"] = Q.groupby("ageb", observed=True).agg(n=("r1", "size"), r1_bps=("r1", lambda x: x.mean()*1e4),
                                                            pos=("pos", "mean")).round(2)
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): T.append(t.assign(coin=coin))
    if T:
        T = pd.concat(T, ignore_index=True)
        nl = T["net_profit_loss_percent"].sort_values(ascending=False)
        out["trades"] = {"n": int(len(T)), "sum_net": round(float(nl.sum()), 2),
                         "top5_share": round(float(nl.head(5).sum() / nl.sum()), 3) if nl.sum() != 0 else np.nan,
                         "win_rate": round(float((nl > 0).mean()), 3)}
        out["trades"] = pd.Series(out["trades"])
    return out
