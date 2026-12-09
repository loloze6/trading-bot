def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            r = b["close"].shift(-1) / b["close"] - 1
            pos = b["postRebalance_current_allocation"].fillna(0)
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": pos, "ret": r,
                "fc": b["forecast"].fillna(0),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "raw": b.get("debug_info.components.smooth_rise.last_history_value"),
            })
            c = b["close"]
            df["r28"] = c / c.shift(28) - 1
            dr = c.pct_change().abs()
            df["eff"] = (c - c.shift(28)).abs() / (c.diff().abs().rolling(28).sum())
            for h in (3, 7, 14, 28):
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["i"] = np.arange(len(df))
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = d.groupby("coin")["ret"].mean()
    d["mu"] = d["coin"].map(mu)
    d["gain"] = d["pos"] * d["ret"]
    d["mkt"] = d["pos"] * d["mu"]
    d["timing"] = d["gain"] - d["mkt"]
    a = d[(d["agit"] == "agitated") & d["ret"].notna()]
    out = {}
    out["overall"] = pd.Series({"days": len(a), "mean_gain_bps": a.gain.mean()*1e4,
        "mkt_part_bps": a.mkt.mean()*1e4, "timing_bps": a.timing.mean()*1e4,
        "t_gain": stats.ttest_1samp(a.gain, 0).statistic,
        "t_timing": stats.ttest_1samp(a.timing, 0).statistic,
        "share_in_pos": (a.pos != 0).mean()})
    def summ(g):
        return pd.Series({"n": len(g), "inpos": (g.pos != 0).mean(),
            "gain_bps": g.gain.mean()*1e4, "sum_gain": g.gain.sum(),
            "timing_bps": g.timing.mean()*1e4,
            "coin_ret_bps": g.ret.mean()*1e4,
            "t_gain": stats.ttest_1samp(g.gain, 0).statistic if len(g) > 2 else np.nan})
    out["by_coin"] = a.groupby("coin").apply(summ)
    out["by_window"] = a.groupby("win").apply(summ)
    out["by_trend"] = a.groupby("trend").apply(summ)
    # top days concentration
    s = a.gain.sort_values(ascending=False)
    out["concentration"] = pd.Series({"total": s.sum(), "top10": s.head(10).sum(),
        "top30": s.head(30).sum(), "bottom10": s.tail(10).sum()})
    # horizons on non-overlapping grid in agitated, forecast >0 vs ==0, excess
    res = []
    for h in (3, 7, 14, 28):
        g = a[(a.i % h == 0) & a[f"f{h}"].notna()].copy()
        mh = d[(d.i % h == 0) & d[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g.coin.map(mh)
        pos_ = g[g.fc > 0]; zer = g[g.fc == 0]
        res.append({"h": h, "n_pos": len(pos_), "ex_pos": pos_.ex.mean(), "n_zero": len(zer),
            "ex_zero": zer.ex.mean(),
            "t_diff": stats.ttest_ind(pos_.ex, zer.ex, equal_var=False).statistic,
            "rho_fc": stats.spearmanr(g.fc, g.ex).correlation,
            "rho_r28": stats.spearmanr(g.r28, g.ex, nan_policy="omit").correlation,
            "rho_eff_up": stats.spearmanr(g[g.r28 > 0].eff, g[g.r28 > 0].ex, nan_policy="omit").correlation,
            "rho_r28_down": stats.spearmanr(g[g.r28 < 0].r28, g[g.r28 < 0].ex, nan_policy="omit").correlation})
    out["horizons"] = pd.DataFrame(res)
    # 14-day grid by trend x forecast>0
    g = a[(a.i % 14 == 0) & a.f14.notna()].copy()
    m14 = d[(d.i % 14 == 0) & d.f14.notna()].groupby("coin")["f14"].mean()
    g["ex"] = g.f14 - g.coin.map(m14)
    g["sig"] = g.fc > 0
    out["grid14_trend_sig"] = g.groupby(["trend", "sig"])["ex"].agg(["count", "mean", "median"])
    g["r28q"] = pd.qcut(g.r28, 5, labels=False, duplicates="drop")
    out["grid14_r28_quint"] = g.groupby("r28q").agg(n=("ex", "size"), r28=("r28", "mean"), ex=("ex", "mean"), f14=("f14", "mean"))
    up = g[g.r28 > 0].copy()
    up["effq"] = pd.qcut(up.eff, 3, labels=False)
    out["grid14_up_eff_tercile"] = up.groupby("effq").agg(n=("ex", "size"), eff=("eff", "mean"), r28=("r28", "mean"), ex=("ex", "mean"))
    # calm comparison
    cl = d[(d.agit == "calm") & (d.i % 14 == 0) & d.f14.notna()].copy()
    cl["ex"] = cl.f14 - cl.coin.map(m14)
    cl["r28q"] = pd.qcut(cl.r28, 5, labels=False, duplicates="drop")
    out["calm_r28_quint"] = cl.groupby("r28q").agg(n=("ex", "size"), r28=("r28", "mean"), ex=("ex", "mean"))
    return out
