def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            n = len(b)
            fwd3 = c.shift(-3) / c - 1
            fwd1 = c.shift(-1) / c - 1
            r1 = c.pct_change()
            r3 = c / c.shift(3) - 1
            r5 = c / c.shift(5) - 1
            r10 = c / c.shift(10) - 1
            r20 = c / c.shift(20) - 1
            hi30 = c.rolling(30, min_periods=20).max()
            lo30 = c.rolling(30, min_periods=20).min()
            gap = c / hi30 - 1
            pos30 = (c - lo30) / (hi30 - lo30)
            vol20 = r1.rolling(20, min_periods=15).std()
            vol5 = r1.rolling(5).std()
            rng = (b["high"] - b["low"]) / c
            clv = (c - b["low"]) / (b["high"] - b["low"])
            volu = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            up_streak = (r1 > 0).astype(int)
            df = pd.DataFrame({
                "coin": coin, "win": w, "i": np.arange(n),
                "fwd3": fwd3, "fwd1": fwd1, "r1": r1, "r3": r3, "r5": r5, "r10": r10, "r20": r20,
                "gap": gap, "pos30": pos30, "vol20": vol20, "volratio": vol5 / vol20,
                "rng_z": rng / vol20, "clv": clv, "volu": volu,
                "r1z": r1 / vol20, "r5z": r5 / (vol20 * np.sqrt(5)), "r10z": r10 / (vol20 * np.sqrt(10)),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "fc": b["forecast"].astype(float),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # coin mean 3-bar over all windows, grid
    g = d[d["i"] % 3 == 0].dropna(subset=["fwd3"]).copy()
    cm = g.groupby("coin")["fwd3"].mean()
    g["ex3"] = g["fwd3"] - g["coin"].map(cm)
    fa = g[g["fa"]].copy()
    out = {}
    out["n_fa_grid_by_coin"] = fa.groupby("coin")["ex3"].agg(["count", "mean"])
    feats = ["gap", "pos30", "r1", "r3", "r5", "r10", "r20", "vol20", "volratio", "rng_z", "clv", "volu", "r1z", "r5z", "r10z"]
    res = []
    for f in feats:
        s = fa.dropna(subset=[f])
        if len(s) < 60: continue
        q = pd.qcut(s[f].rank(method="first"), 3, labels=[0, 1, 2])
        top = s[q == 2]["ex3"]; bot = s[q == 0]["ex3"]; mid = s[q == 1]["ex3"]
        t = stats.ttest_ind(top, bot, equal_var=False).statistic
        rho = stats.spearmanr(s[f], s["ex3"]).correlation
        res.append([f, len(s), bot.mean(), mid.mean(), top.mean(), t, rho])
    out["feature_thirds_fa"] = pd.DataFrame(res, columns=["feat", "n", "bot", "mid", "top", "t_top_bot", "spearman"]).round(4)
    out["weekday_fa"] = fa.groupby("wd")["ex3"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))]).round(4)
    out["fa_overall"] = pd.Series({"n": len(fa), "mean_ex3": fa["ex3"].mean(), "mean_fwd3": fa["fwd3"].mean(),
                                   "t": fa["ex3"].mean() / (fa["ex3"].std() / np.sqrt(len(fa)))}).round(4)
    # gap x r1 interaction
    s = fa.dropna(subset=["gap", "r1"])
    s["gq"] = pd.qcut(s["gap"].rank(method="first"), 3, labels=["far", "mid", "near"])
    s["up"] = np.where(s["r1"] > 0, "up", "down")
    out["gap_by_updown"] = s.groupby(["gq", "up"])["ex3"].agg(["count", "mean"]).round(4)
    # by year
    return out
