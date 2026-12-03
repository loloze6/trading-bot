def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean returns per horizon over all windows, non-overlapping grid
        means = {}
        for h in (1, 3, 5, 10):
            r = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    r.append(c[i + h] / c[i] - 1)
            means[h] = np.mean(r) if r else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rng = (b["high"] - b["low"])
            mult = rng / rng.rolling(20, min_periods=20).mean()
            ret1 = b["close"] / b["open"] - 1
            c = b["close"].values
            n = len(b)
            for i in range(0, n, 5):
                if b.loc[i, "regime_trend"] != "choppy" or b.loc[i, "regime_agitation"] != "calm":
                    continue
                d = {"coin": coin, "win": w, "year": pd.Timestamp(b.loc[i, "timestamp"]).year,
                     "mult": mult.iloc[i], "fc": b.loc[i, "forecast"], "dayret": ret1.iloc[i]}
                for h in (1, 3, 5, 10):
                    d[f"x{h}"] = (c[i + h] / c[i] - 1 - means[h]) if i + h < n else np.nan
                    d[f"r{h}"] = (c[i + h] / c[i] - 1) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows).dropna(subset=["mult", "x5"])
    df["terc"] = pd.qcut(df["mult"].rank(method="first"), 3, labels=["low", "mid", "high"])
    df["quint"] = pd.qcut(df["mult"].rank(method="first"), 5, labels=False)
    out = {}
    out["n"] = len(df)
    out["by_tercile"] = df.groupby("terc")[["mult", "x1", "x3", "x5", "x10", "r5"]].agg(["mean"]).round(4)
    out["by_quint_x5"] = df.groupby("quint")["x5"].agg(["count", "mean", "median"]).round(4)
    def tt(g):
        a = g.loc[g.terc == "high", "x5"]; bb = g.loc[g.terc == "low", "x5"]
        t = stats.ttest_ind(a, bb, equal_var=False).statistic if len(a) > 2 and len(bb) > 2 else np.nan
        return pd.Series({"n": len(g), "diff": a.mean() - bb.mean(), "t": t,
                          "spear": stats.spearmanr(g["mult"], g["x5"]).correlation})
    out["by_coin"] = df.groupby("coin").apply(tt).round(3)
    out["by_year"] = df.groupby("year").apply(tt).round(3)
    sp = {}
    for h in (1, 3, 5, 10):
        s = df.dropna(subset=[f"x{h}"])
        a = s.loc[s.terc == "high", f"x{h}"]; bb = s.loc[s.terc == "low", f"x{h}"]
        sp[h] = {"diff": a.mean() - bb.mean(), "t": stats.ttest_ind(a, bb, equal_var=False).statistic,
                 "spear": stats.spearmanr(s["mult"], s[f"x{h}"]).correlation, "n": len(s)}
    out["by_horizon"] = pd.DataFrame(sp).T.round(4)
    df["daysign"] = np.where(df["dayret"] > 0, "up", "down")
    out["by_daysign_terc"] = df.groupby(["daysign", "terc"])["x5"].agg(["count", "mean"]).round(4)
    out["high_only_t"] = stats.ttest_1samp(df.loc[df.terc == "high", "x5"], 0).statistic
    out["low_only_t"] = stats.ttest_1samp(df.loc[df.terc == "low", "x5"], 0).statistic
    out["x5_std_by_terc"] = df.groupby("terc")["x5"].std().round(4)
    return out
