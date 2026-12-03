def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    allgrid = {}
    for coin, wins in data["bars"].items():
        coin_rets = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(b)
            idx = np.arange(0, n - H, H)
            fwd = c.shift(-H) / c - 1
            coin_rets += list(fwd.iloc[idx].dropna())
            lr = np.log(c).diff()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "fwd": fwd,
                "fwd1": c.shift(-1) / c - 1,
                "r1": c.pct_change(1), "r5": c.pct_change(5), "r20": c.pct_change(20),
                "vol20": lr.rolling(20).std(),
                "pos20": (c - b["low"].rolling(20).min()) / (b["high"].rolling(20).max() - b["low"].rolling(20).min()),
                "dd60": c / c.rolling(60, min_periods=20).max() - 1,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "age": b.get("debug_info.components.agit_age.last_history_value"),
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "body": (c - b["open"]) / (b["high"] - b["low"]),
                "rng": (b["high"] - b["low"]) / c,
            })
            f["rng_rel"] = f["rng"] / f["rng"].rolling(20).mean()
            low20 = b["low"].rolling(20).min()
            # days since 20-day low
            f["since_low"] = b["low"].rolling(20).apply(lambda x: len(x) - 1 - np.argmin(x), raw=True)
            # falling-agitated run length inside window
            run = np.zeros(n); k = 0
            for i, v in enumerate(f["fa"].values):
                k = k + 1 if v else 0; run[i] = k
            f["fa_run"] = run
            f["grid"] = False
            f.loc[idx, "grid"] = True
            rows.append(f)
        allgrid[coin] = np.mean(coin_rets) if coin_rets else np.nan
    df = pd.concat(rows, ignore_index=True)
    df["drift"] = df["coin"].map(allgrid)
    df["ex"] = df["fwd"] - df["drift"]
    g = df[df["grid"] & df["fa"] & df["ex"].notna()].copy()
    out = {"n_cases": len(g), "mean_ex": g["ex"].mean(), "t_ex": stats.ttest_1samp(g["ex"], 0).statistic}
    feats = ["age", "fa_run", "r1", "r5", "r20", "vol20", "pos20", "dd60", "since_low", "body", "rng_rel"]
    res = []
    for ft in feats:
        s = g[[ft, "ex"]].dropna()
        if len(s) < 30: continue
        r, p = stats.spearmanr(s[ft], s["ex"])
        q = pd.qcut(s[ft].rank(method="first"), 3, labels=False)
        lo, hi = s["ex"][q == 0], s["ex"][q == 2]
        res.append([ft, len(s), r, p, lo.mean(), s["ex"][q == 1].mean(), hi.mean(),
                    stats.ttest_ind(hi, lo, equal_var=False).statistic])
    out["features_tercile"] = pd.DataFrame(res, columns=["feat", "n", "rho", "p", "low", "mid", "high", "t_hi_lo"])
    out["by_window"] = g.groupby("win")["ex"].agg(["count", "mean"])
    out["by_coin"] = g.groupby("coin")["ex"].agg(["count", "mean"])
    # daily next-day returns in regime by weekday
    d1 = df[df["fa"] & df["fwd1"].notna()]
    out["weekday_1d"] = d1.groupby("wd")["fwd1"].agg(["count", "mean"])
    # 1-day forward after large moves in regime
    d1 = d1.copy()
    d1["r1q"] = pd.qcut(d1["r1"].rank(method="first"), 5, labels=False)
    out["r1_quint_next1d"] = d1.groupby("r1q").agg(n=("fwd1", "count"), r1=("r1", "mean"), next=("fwd1", "mean"))
    return out
