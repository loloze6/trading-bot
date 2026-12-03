def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            rets += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(rets) if rets else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "pos": np.arange(len(b)),
                "fwd": c.shift(-H) / c - 1,
                "ret1": r1 / sd30,
                "ret3": (c / c.shift(3) - 1) / (sd30 * np.sqrt(3)),
                "ret5": (c / c.shift(5) - 1) / (sd30 * np.sqrt(5)),
                "ret14": (c / c.shift(14) - 1) / (sd30 * np.sqrt(14)),
                "ret30": (c / c.shift(30) - 1) / (sd30 * np.sqrt(30)),
                "volratio": r1.rolling(7).std() / r1.rolling(60, min_periods=30).std(),
                "rangew": ((b["high"] - b["low"]) / c) / sd30,
                "clpos": (c - b["low"]) / (b["high"] - b["low"]),
                "dd20": c / c.rolling(20).max() - 1,
                "up20": c / c.rolling(20).min() - 1,
                "volu": b["volume"] / b["volume"].rolling(30, min_periods=15).mean(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fc": b["forecast"],
                "alloc": b["postRebalance_current_allocation"],
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            # run length of falling calm
            fcm = (f.trend == "falling") & (f.agit == "calm")
            grp = (fcm != fcm.shift()).cumsum()
            f["age"] = fcm.groupby(grp).cumcount() + 1
            f["fcm"] = fcm
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    d["drift"] = d["coin"].map(drift)
    d["ex"] = d["fwd"] - d["drift"]
    g = d[(d.pos % H == 0) & d.fcm & d.fwd.notna()].copy()
    out = {"n grid falling calm": len(g), "mean ex": g.ex.mean(),
           "t ex": stats.ttest_1samp(g.ex, 0).statistic}
    feats = ["ret1", "ret3", "ret5", "ret14", "ret30", "volratio", "rangew", "clpos",
             "dd20", "up20", "volu", "age"]
    corr = []
    for k in feats:
        s = g[[k, "ex"]].replace([np.inf, -np.inf], np.nan).dropna()
        r = s[k].corr(s["ex"], method="spearman")
        n = len(s)
        t = r * np.sqrt((n - 2) / (1 - r * r))
        q = pd.qcut(s[k].rank(method="first"), 5, labels=False)
        m = s.groupby(q)["ex"].mean()
        corr.append([k, n, r, t] + list(m.values * 100))
    out["spearman ex vs feature, quintile means %"] = pd.DataFrame(
        corr, columns=["feat", "n", "rho", "t", "q1", "q2", "q3", "q4", "q5"]).round(3)
    out["by weekday"] = d[d.fcm & d.fwd.notna()].assign(r1n=d["fwd"]).groupby("wd").apply(
        lambda x: pd.Series({"n": len(x), "next1": np.nan})).head(0)
    # 1-day next return by weekday in fcm
    dd = d.copy()
    dd["nx1"] = dd.groupby(["coin", "win"])["fwd"].transform(lambda s: s) * 0
    out["by window"] = g.groupby("win")["ex"].agg(["count", "mean"]).round(4)
    out["by coin"] = g.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    out["age buckets"] = g.groupby(pd.cut(g.age, [0, 20, 40, 80, 160, 1000]))["ex"].agg(["count", "mean", "std"]).round(4)
    return out
