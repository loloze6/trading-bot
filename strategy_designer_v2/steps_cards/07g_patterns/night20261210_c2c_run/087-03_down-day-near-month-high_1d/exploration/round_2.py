def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); o = b["open"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            for k in [1, 5]:
                b["fwd%d" % k] = c.shift(-k) / c - 1
                b["grid%d" % k] = (np.arange(len(b)) % k) == 0
            b["r1"] = c / c.shift(1) - 1
            b["r3"] = c / c.shift(3) - 1
            b["r10"] = c / c.shift(10) - 1
            b["near30"] = c / c.rolling(30, min_periods=20).max() - 1
            b["near10"] = c / c.rolling(10, min_periods=7).max() - 1
            b["clv"] = (c - l) / (h - l).replace(0, np.nan)
            b["upper_wick"] = (h - np.maximum(o, c)) / (h - l).replace(0, np.nan)
            up = (c > c.shift(1)).astype(int)
            b["upstreak"] = up.groupby((up == 0).cumsum()).cumsum()
            b["vol20"] = b["r1"].rolling(20, min_periods=10).std()
            b["r10z"] = b["r10"] / (b["vol20"] * np.sqrt(10))
            b["r3z"] = b["r3"] / (b["vol20"] * np.sqrt(3))
            b["coin"] = coin; b["win"] = w
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    for k in [1, 5]:
        g = d[d["grid%d" % k] & d["fwd%d" % k].notna()]
        drift = g.groupby("coin")["fwd%d" % k].mean()
        d["adj%d" % k] = d["fwd%d" % k] - d["coin"].map(drift)
    for k in [1, 5]:
        s = d[d["grid%d" % k] & d["fa"] & d["adj%d" % k].notna()]
        out["fa_mean_adj%d" % k] = "n=%d mean=%.4f t=%.2f" % (len(s), s["adj%d" % k].mean(), s["adj%d" % k].mean() / (s["adj%d" % k].std() / np.sqrt(len(s))))
        res = {}
        for col in ["near30", "near10", "r1", "r3z", "r10z", "clv", "upper_wick", "upstreak", "vol20"]:
            x = s[[col, "adj%d" % k]].dropna()
            sp = stats.spearmanr(x[col], x["adj%d" % k])
            x = x.assign(q=pd.qcut(x[col].rank(method="first"), 3, labels=False))
            m = x.groupby("q")["adj%d" % k].mean()
            res[col] = {"n": len(x), "rho": sp.correlation, "p": sp.pvalue, "q0": m[0], "q1": m[1], "q2": m[2]}
        out["corr_h%d" % k] = pd.DataFrame(res).T
    # book: fa days, largest gains/losses context
    s1 = d[d["fa"] & d["fwd1"].notna()].copy()
    s1["held"] = s1["postRebalance_current_allocation"].astype(float)
    s1["pnl"] = s1["held"] * s1["fwd1"]
    s1["pq"] = pd.qcut(s1["pnl"].rank(method="first"), 10, labels=False)
    out["pnl_decile_context"] = s1.groupby("pq")[["pnl", "r1", "r3z", "near30", "clv"]].mean()
    out["fa_by_coin_h1"] = s1.groupby("coin")["adj1"].agg(["count", "mean"])
    return out
