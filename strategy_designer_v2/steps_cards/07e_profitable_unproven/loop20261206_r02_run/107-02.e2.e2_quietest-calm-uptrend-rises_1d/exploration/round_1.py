def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["coin"] = coin; b["win"] = w
            b["r1"] = c.shift(-1) / c - 1
            pv = b["postRebalance_total_value"]
            b["book1"] = pv.shift(-1) / pv - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            lr = np.log(c).diff()
            b["up20"] = (lr > 0).rolling(20).mean()
            b["up40"] = (lr > 0).rolling(40).mean()
            b["ret20"] = c / c.shift(20) - 1
            b["ret60"] = c / c.shift(60) - 1
            b["vol60"] = lr.rolling(60).std()
            b["hi_dist"] = c / c.rolling(60).max() - 1
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos_i"] = np.arange(len(b))
            for h in (5, 10, 20, 40):
                b[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    mu = B.groupby("coin")["r1"].mean()
    B["mu"] = B["coin"].map(mu)
    R = B[B["inreg"] & B["r1"].notna()].copy()
    R["mkt"] = R["pos"] * R["mu"]
    R["timing"] = R["pos"] * (R["r1"] - R["mu"])
    daily = R.groupby(["win", "timestamp"]).agg(book=("book1", "mean"), mkt=("mkt", "mean"),
                                                 timing=("timing", "mean"), hold=("r1", "mean"))
    out["decomp_bps"] = (daily.mean() * 1e4).round(2)
    out["sharpe_book_hold"] = pd.Series({k: daily[k].mean() / daily[k].std() * np.sqrt(365) for k in ["book", "hold"]}).round(3)
    out["n_days"] = len(daily)
    out["mean_pos"] = round(R["pos"].mean(), 3)
    bc = R.groupby("coin").agg(n=("book1", "size"), book_bps=("book1", "mean"), hold_bps=("r1", "mean"),
                               timing_bps=("timing", "mean"), pos=("pos", "mean"))
    bc[["book_bps", "hold_bps", "timing_bps"]] *= 1e4
    bc["book_sum_share"] = R.groupby("coin")["book1"].sum() / R["book1"].sum()
    out["by_coin"] = bc.round(3)
    by = R.groupby("year").agg(n=("book1", "size"), book_bps=("book1", "mean"), hold_bps=("r1", "mean"), timing_bps=("timing", "mean"))
    by[["book_bps", "hold_bps", "timing_bps"]] *= 1e4
    out["by_year"] = by.round(2)
    bw = R.groupby("win").agg(n=("book1", "size"), book_bps=("book1", "mean"), hold_bps=("r1", "mean"))
    bw[["book_bps", "hold_bps"]] *= 1e4
    out["by_window"] = bw.round(2)
    # top days share
    d = daily["book"].sort_values(ascending=False)
    out["top10days_share_of_sum"] = round(d.head(10).sum() / d.sum(), 3)
    # features vs forward returns on grids, in regime
    res = []
    feats = ["forecast", "up20", "up40", "ret20", "ret60", "vol60", "hi_dist"]
    for h in (5, 10, 20, 40):
        g = B[(B["pos_i"] % h == 0) & B["inreg"] & B[f"f{h}"].notna()].copy()
        drift = B[(B["pos_i"] % h == 0) & B[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        res.append({"feat": "mean_ex", "h": h, "n": len(g), "val": g["ex"].mean() * 100,
                    "t": stats.ttest_1samp(g["ex"], 0).statistic, "tot%": g[f"f{h}"].mean() * 100})
        for f in feats:
            gg = g[[f, "ex"]].dropna()
            if len(gg) > 10:
                rho, p = stats.spearmanr(gg[f], gg["ex"])
                res.append({"feat": f, "h": h, "n": len(gg), "val": rho, "t": rho * np.sqrt((len(gg) - 2) / (1 - rho ** 2)), "tot%": np.nan})
    out["feat_vs_fwd_excess"] = pd.DataFrame(res).round(3)
    # in-regime vs out of regime coin returns
    out["coin_r1_bps_inreg_vs_out"] = (B.groupby("inreg")["r1"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 1e4)).round(2)
    return out
