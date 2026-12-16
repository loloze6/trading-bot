def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    for H in [3, 5, 10]:
        rows = []; allg = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True).copy()
                c = b["close"].astype(float); v = b["volume"].astype(float)
                b["fwd"] = c.shift(-H) / c - 1
                b["r1"] = c.pct_change()
                b["r20"] = c / c.shift(20) - 1
                b["r10"] = c / c.shift(10) - 1
                b["ma20d"] = c / c.rolling(20).mean() - 1
                b["vol20"] = b["r1"].rolling(20).std()
                b["r20z"] = b["r20"] / (b["vol20"] * np.sqrt(20))
                b["hi20"] = c / b["high"].rolling(20).max() - 1
                b["vr"] = v / v.shift(1).rolling(30).mean()
                b["coin"] = coin; b["win"] = w
                b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
                b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
                g = b.iloc[::H]
                allg.append(g[["coin", "fwd"]].dropna())
                rows.append(g[(g["regime_trend"] == "rising") & (g["regime_agitation"] == "calm")])
        d = pd.concat(rows).dropna(subset=["fwd"])
        drift = pd.concat(allg).groupby("coin")["fwd"].mean()
        d["sx"] = -(d["fwd"] - d["coin"].map(drift))
        def dayt(s, days):
            x = pd.DataFrame({"s": s.values, "d": days.values}).groupby("d")["s"].sum()
            n = len(x); m = s.mean()
            dev = (pd.DataFrame({"s": (s - m).values, "d": days.values}).groupby("d")["s"].sum())
            se = np.sqrt((dev ** 2).sum()) / len(s) * np.sqrt(n / max(n - 1, 1))
            return m / se, n
        for col in ["r20", "r20z", "ma20d", "r10", "r1", "hi20"]:
            x = d.dropna(subset=[col])
            # graded short signal: falls below zero
            neg = x[x[col] < 0]; pos = x[x[col] >= 0]
            t, nd = dayt(neg["sx"], neg["day"])
            rho = stats.spearmanr(x[col], x["sx"])
            out[f"H{H}_{col}"] = pd.Series({"n_neg": len(neg), "days_neg": nd, "sx_neg": neg["sx"].mean(),
                "t_neg_day": t, "sx_pos": pos["sx"].mean(), "welch_neg_pos": stats.ttest_ind(neg["sx"], pos["sx"], equal_var=False).statistic,
                "rho": rho.correlation, "p": rho.pvalue})
        x = d.dropna(subset=["r20"])
        x = x[x["r20"] < 0]
        out[f"H{H}_r20neg_by_coin_yr"] = pd.concat([x.groupby("coin")["sx"].agg(["size", "mean"]),
                                                     x.groupby("yr")["sx"].agg(["size", "mean"])])
        # thin-volume single up day
        u = d[(d["r1"] > 0)].dropna(subset=["vr"])
        u = u.assign(b=pd.qcut(u["vr"].rank(method="first"), 3, labels=False))
        out[f"H{H}_upday_vr_terciles"] = u.groupby("b").agg(lo=("vr", "min"), hi=("vr", "max"), n=("sx", "size"), sx=("sx", "mean"))
    return out
