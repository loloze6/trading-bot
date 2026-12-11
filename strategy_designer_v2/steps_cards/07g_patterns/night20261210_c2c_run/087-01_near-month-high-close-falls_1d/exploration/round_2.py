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
            r1 = c.pct_change()
            vol20 = r1.rolling(20, min_periods=15).std()
            hi30 = c.rolling(30, min_periods=20).max()
            df = pd.DataFrame({
                "coin": coin, "win": w, "i": np.arange(n),
                "fwd1": c.shift(-1) / c - 1,
                "fwd3": c.shift(-3) / c - 1,
                "fwd5": c.shift(-5) / c - 1,
                "r1": r1, "r5": c / c.shift(5) - 1, "r10": c / c.shift(10) - 1,
                "gap": c / hi30 - 1,
                "volu": b["volume"] / b["volume"].rolling(20, min_periods=10).mean(),
                "clv": (c - b["low"]) / (b["high"] - b["low"]),
                "rng_z": (b["high"] - b["low"]) / c / vol20,
                "vol20": vol20,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "pos": b["postRebalance_current_allocation"].astype(float),
            })
            df["pnl1"] = df["pos"] * df["fwd1"]
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    feats = ["gap", "r1", "r5", "r10", "volu", "clv", "rng_z", "vol20"]
    # 1-day horizon, every bar is its own grid cell
    a = d.dropna(subset=["fwd1"]).copy()
    cm1 = a.groupby("coin")["fwd1"].mean()
    a["ex1"] = a["fwd1"] - a["coin"].map(cm1)
    fa1 = a[a["fa"]]
    res = []
    for f in feats:
        s = fa1.dropna(subset=[f])
        q = pd.qcut(s[f].rank(method="first"), 3, labels=[0, 1, 2])
        top = s[q == 2]["ex1"]; bot = s[q == 0]["ex1"]
        res.append([f, len(s), bot.mean(), s[q == 1]["ex1"].mean(), top.mean(),
                    stats.ttest_ind(top, bot, equal_var=False).statistic])
    out["h1_thirds_fa"] = pd.DataFrame(res, columns=["feat", "n", "bot", "mid", "top", "t"]).round(4)
    # 3-day horizon, three grid offsets: robustness of gap, r5, volu
    res = []
    for off in [0, 1, 2]:
        g = d[(d["i"] % 3 == off)].dropna(subset=["fwd3"]).copy()
        cm = g.groupby("coin")["fwd3"].mean()
        g["ex3"] = g["fwd3"] - g["coin"].map(cm)
        g = g[g["fa"]]
        for f in ["gap", "r5", "volu", "clv"]:
            s = g.dropna(subset=[f])
            q = pd.qcut(s[f].rank(method="first"), 3, labels=[0, 1, 2])
            res.append([off, f, len(s), s[q == 0]["ex3"].mean(), s[q == 2]["ex3"].mean(),
                        stats.ttest_ind(s[q == 2]["ex3"], s[q == 0]["ex3"], equal_var=False).statistic])
    out["h3_offsets"] = pd.DataFrame(res, columns=["off", "feat", "n", "bot", "top", "t"]).round(4)
    # book: fa coin-days, pnl and largest losses context
    fb = d[d["fa"]].dropna(subset=["pnl1"])
    out["book_fa"] = pd.Series({"n": len(fb), "mean_pnl1": fb["pnl1"].mean(),
                                "mean_fwd1": fb["fwd1"].mean(),
                                "share_short": (fb["pos"] < 0).mean()}).round(5)
    worst = fb.nsmallest(max(1, len(fb) // 20), "pnl1")
    best = fb.nlargest(max(1, len(fb) // 20), "pnl1")
    out["before_worst_vs_best"] = pd.DataFrame({
        "worst": worst[feats].mean(), "best": best[feats].mean(), "all": fb[feats].mean()}).round(4)
    out["fa_by_year_coin_count"] = d[d["fa"]].groupby("win").size()
    return out
