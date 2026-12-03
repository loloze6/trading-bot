def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    hold = {}
    for coin, wins in data["bars"].items():
        r10 = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            for i in range(0, len(b) - H, H):
                r10.append(c[i + H] / c[i] - 1)
        hold[coin] = np.mean(r10) if r10 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            lr = c.pct_change()
            sd30 = lr.rolling(30, min_periods=20).std()
            b["s5"] = (c / c.shift(5) - 1) / (sd30 * np.sqrt(5))
            b["s20"] = (c / c.shift(20) - 1) / (sd30 * np.sqrt(20))
            b["s1"] = lr / sd30
            hi = c.rolling(20, min_periods=15).max(); lo = c.rolling(20, min_periods=15).min()
            b["rpos20"] = (c - lo) / (hi - lo)
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (b["close"] - b["low"]) / rng
            b["wid"] = rng / b["close"] / sd30
            b["vrat"] = b["volume"] / b["volume"].rolling(20, min_periods=15).mean()
            b["vrat5"] = b["volume"].rolling(5).mean() / b["volume"].rolling(30, min_periods=20).mean()
            b["volchg"] = lr.rolling(10).std() / sd30
            b["ma50"] = c / c.rolling(50, min_periods=40).mean() - 1
            b["f10"] = c.shift(-H) / c - 1
            b["f1"] = c.shift(-1) / c - 1
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["grid"] = (np.arange(len(b)) % H == 0)
            b["coin"] = coin; b["win"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.dayofweek
            b["ex10s"] = -(b["f10"] - hold[coin])
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    cc = d[d["cc"]]
    g = cc[cc["grid"]].dropna(subset=["ex10s"])
    out = {}
    out["counts"] = pd.Series({"cc_bars": len(cc), "cc_grid": len(g), "all_bars": len(d),
                               "cc_mean_ex10s": g["ex10s"].mean(),
                               "cc_t": stats.ttest_1samp(g["ex10s"], 0).statistic})
    feats = ["s1", "s5", "s20", "rpos20", "clv", "wid", "vrat", "vrat5", "volchg", "ma50"]
    res = []
    for f in feats:
        x = g.dropna(subset=[f])
        rho, p = stats.spearmanr(x[f], x["ex10s"])
        q = pd.qcut(x[f], 3, labels=False, duplicates="drop")
        m = x.groupby(q)["ex10s"].mean()
        res.append({"feat": f, "n": len(x), "spearman_vs_short_ex": rho, "p": p,
                    "low_third": m.iloc[0], "mid": m.iloc[1] if len(m) > 2 else np.nan, "high_third": m.iloc[-1]})
    out["features_cc_grid"] = pd.DataFrame(res)
    # same on all bars (all regimes) for comparison
    ga = d[d["grid"]].dropna(subset=["ex10s"])
    res = []
    for f in feats:
        x = ga.dropna(subset=[f])
        rho, p = stats.spearmanr(x[f], x["ex10s"])
        res.append({"feat": f, "n": len(x), "spearman": rho, "p": p})
    out["features_all_grid"] = pd.DataFrame(res)
    # daily next-day short return in cc by weekday
    x = cc.dropna(subset=["f1"])
    out["cc_weekday_next1_short"] = x.groupby("wd")["f1"].agg(lambda s: -s.mean()).to_frame("short_mean").join(
        x.groupby("wd")["f1"].agg(lambda s: stats.ttest_1samp(-s, 0).statistic).rename("t")).join(x.groupby("wd").size().rename("n"))
    # by coin
    out["cc_by_coin"] = g.groupby("coin")["ex10s"].agg(["mean", "count"])
    # book: positions
    p = cc["postRebalance_current_allocation"]
    out["book_pos"] = pd.Series({"share_short": (p < 0).mean(), "share_flat": (p == 0).mean(),
                                 "mean_pos_gain": (p * cc["f1"]).mean()})
    return out
