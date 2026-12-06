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
            d["pos"] = 0 + d["postRebalance_current_allocation"].fillna(0)
            d["r1"] = d["close"].shift(-1) / d["close"] - 1
            d["bk1"] = d["total_portfolio_value"].shift(-1) / d["postRebalance_total_value"] - 1
            d["bkfull"] = d["total_portfolio_value"].shift(-1) / d["total_portfolio_value"] - 1
            d["inreg"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            d["raw"] = d["debug_info.components.scaled_week.last_history_value"]
            d["idx"] = np.arange(len(d))
            for h in [1, 3, 5, 10, 20]:
                d[f"f{h}"] = d["close"].shift(-h) / d["close"] - 1
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # coin mean daily return over all windows
    cm = A.groupby("coin")["r1"].mean()
    A["cm1"] = A["coin"].map(cm)
    R = A[A["inreg"] & A["bkfull"].notna()].copy()
    R["mkt"] = R["pos"] * R["cm1"]
    R["timing"] = R["pos"] * (R["r1"] - R["cm1"])
    daily = R.groupby("timestamp").agg(book=("bkfull", "mean"), hold=("r1", "mean"),
                                       mkt=("mkt", "mean"), timing=("timing", "mean"))
    out["decomp_bps"] = (daily.mean() * 1e4).round(2)
    out["regime_hold_excess_vs_coinmean_bps"] = round(float((R["r1"] - R["cm1"]).mean() * 1e4), 2)
    out["mean_pos_in_regime"] = round(float(R["pos"].mean()), 3)
    by = lambda k: R.groupby(k).agg(n=("bkfull", "size"), book_sum=("bkfull", "sum"),
                                     hold_sum=("r1", "sum"), mean_pos=("pos", "mean")).round(3)
    out["by_coin"] = by("coin")
    out["by_win"] = by("win")
    out["by_year"] = by("year")
    # contribution of top days
    s = daily["book"].sort_values(ascending=False)
    out["book_top10_days_share_of_sum"] = round(float(s.head(10).sum() / s.sum()), 3)
    out["book_n_days"] = int(len(s))
    # forecast relation at horizons, non-overlapping grid per window, in regime
    res = []
    for h in [1, 3, 5, 10, 20]:
        cmh = {}
        for coin in A["coin"].unique():
            g = A[(A["coin"] == coin) & (A["idx"] % h == 0)]
            cmh[coin] = g[f"f{h}"].mean()
        G = A[(A["idx"] % h == 0) & A["inreg"] & A[f"f{h}"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(cmh)
        pos = G[G["forecast"] > 0]["ex"]; zer = G[G["forecast"] <= 0]["ex"]
        sl = stats.linregress(G["forecast"], G["ex"])
        rr = G.dropna(subset=["raw"])
        sl2 = stats.linregress(rr["raw"], rr["ex"]) if len(rr) > 5 else None
        res.append({"h": h, "n": len(G), "mean_ex_all": G["ex"].mean(), "mean_raw_all": G[f"f{h}"].mean(),
                    "ex_fc>0": pos.mean(), "ex_fc0": zer.mean(),
                    "welch_t": stats.ttest_ind(pos, zer, equal_var=False).statistic,
                    "t_regime_ex": stats.ttest_1samp(G["ex"], 0).statistic,
                    "slope_t_fc": sl.rvalue / np.sqrt((1 - sl.rvalue**2) / (len(G) - 2)),
                    "slope_t_raw": (sl2.rvalue / np.sqrt((1 - sl2.rvalue**2) / (len(rr) - 2))) if sl2 else np.nan,
                    "n_raw": len(rr)})
    out["horizons"] = pd.DataFrame(res).round(4)
    # raw quintiles at 10d and 5d
    for h in [5, 10]:
        G = A[(A["idx"] % h == 0) & A["inreg"] & A[f"f{h}"].notna() & A["raw"].notna()].copy()
        G["q"] = pd.qcut(G["raw"], 5, labels=False, duplicates="drop")
        out[f"raw_quint_f{h}"] = G.groupby("q").agg(n=(f"f{h}", "size"), raw=("raw", "mean"),
                                                    fwd=(f"f{h}", "mean")).round(4)
    # book daily return by position on vs off, and by forecast bucket (daily)
    R["fcb"] = pd.cut(R["forecast"], [-0.1, 0.001, 5, 10, 20.1])
    out["daily_by_fc_bucket"] = R.groupby("fcb", observed=True).agg(n=("r1", "size"), r1_bps=("r1", lambda x: x.mean()*1e4),
                                                                     book_bps=("bkfull", lambda x: x.mean()*1e4)).round(2)
    # regime-days: position held vs not and coin return
    R["held"] = R["pos"].abs() > 1e-6
    out["held_vs_not"] = R.groupby("held").agg(n=("r1", "size"), r1_bps=("r1", lambda x: x.mean()*1e4)).round(2)
    # trend age proxy: days since regime started inside window
    R2 = A.copy()
    R2["blk"] = (R2["inreg"] != R2.groupby(["coin","win"])["inreg"].shift()).cumsum()
    R2["age"] = R2.groupby("blk").cumcount()
    Q = R2[R2["inreg"] & R2["r1"].notna()].copy()
    Q["ageb"] = pd.cut(Q["age"], [-1, 10, 30, 60, 1000])
    out["r1_by_regime_age"] = Q.groupby("ageb", observed=True).agg(n=("r1","size"), r1_bps=("r1", lambda x: x.mean()*1e4),
                                                                   ex_bps=("r1", lambda x: (x - Q.loc[x.index,"cm1"]).mean()*1e4)).round(2)
    return out
