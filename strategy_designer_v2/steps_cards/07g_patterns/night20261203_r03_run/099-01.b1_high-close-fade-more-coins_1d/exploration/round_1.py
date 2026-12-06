def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = (h - l)
            b["cl"] = (c - l) / rng.replace(0, np.nan)
            b["r1"] = c / c.shift(1) - 1
            b["r3"] = c / c.shift(3) - 1
            b["r10"] = c / c.shift(10) - 1
            b["r20"] = c / c.shift(20) - 1
            vol20 = b["r1"].rolling(20, min_periods=10).std()
            b["range_rel"] = (rng / c) / vol20
            b["r1z"] = b["r1"] / vol20
            b["vol_rel"] = vol20 / b["r1"].rolling(60, min_periods=30).std()
            b["volu_rel"] = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            b["hi20"] = c / h.rolling(20, min_periods=10).max() - 1
            b["body"] = (c - o) / rng.replace(0, np.nan)
            b["f2"] = c.shift(-2) / c - 1
            b["f5"] = c.shift(-5) / c - 1
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.dayofweek
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b)
    a = pd.concat(rows, ignore_index=True)
    rc = a[a["rc"]]
    g2 = rc[(rc["pos"] % 2 == 0)].dropna(subset=["f2"])
    drift2 = a[(a["pos"] % 2 == 0)]["f2"].mean()
    out = {}
    out["rc_share_bars"] = float(a["rc"].mean())
    out["n_grid_rc"] = len(g2)
    out["drift2_all"] = float(drift2)
    out["rc_mean_f2"] = float(g2["f2"].mean())
    res = []
    for f in ["cl", "r1", "r1z", "r3", "r10", "r20", "range_rel", "vol_rel", "volu_rel", "hi20", "body"]:
        d = g2.dropna(subset=[f])
        q = pd.qcut(d[f], 5, labels=False, duplicates="drop")
        m = d.groupby(q)["f2"].mean()
        lo = d[q == q.min()]["f2"]; hi = d[q == q.max()]["f2"]
        t = stats.ttest_ind(hi, lo, equal_var=False).statistic
        rho = stats.spearmanr(d[f], d["f2"]).correlation
        res.append([f, len(d)] + [round(x * 100, 3) for x in m.values] + [round(t, 2), round(rho, 3)])
    out["quintiles_f2_pct"] = pd.DataFrame(res, columns=["feat", "n", "q1", "q2", "q3", "q4", "q5", "t_q5_q1", "spearman"])
    g5 = rc[(rc["pos"] % 5 == 0)].dropna(subset=["f5"])
    res = []
    for f in ["cl", "r1", "r3", "r10", "r20", "range_rel", "vol_rel", "volu_rel", "hi20"]:
        d = g5.dropna(subset=[f])
        q = pd.qcut(d[f], 5, labels=False, duplicates="drop")
        m = d.groupby(q)["f5"].mean()
        t = stats.ttest_ind(d[q == q.max()]["f5"], d[q == q.min()]["f5"], equal_var=False).statistic
        res.append([f, len(d)] + [round(x * 100, 3) for x in m.values] + [round(t, 2)])
    out["quintiles_f5_pct"] = pd.DataFrame(res, columns=["feat", "n", "q1", "q2", "q3", "q4", "q5", "t"])
    out["by_weekday_f2"] = g2.groupby("wd")["f2"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 100)
    out["by_coin_f2"] = g2.groupby("coin")["f2"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 100)
    out["by_year_f2"] = g2.groupby("year")["f2"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 100)
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w
            dd.append(d)
    D = pd.concat(dd)
    D = D[D["book_return"].notna() & (D["book_return"] != 0)]
    out["book_active_days"] = len(D)
    out["book_mean_bps"] = float(D["book_return"].mean() * 1e4)
    out["book_by_coin_bps"] = D.groupby("coin")["book_return"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    return out
