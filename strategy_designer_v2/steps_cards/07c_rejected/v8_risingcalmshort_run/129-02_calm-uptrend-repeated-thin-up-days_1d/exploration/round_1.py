def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            ret1 = c.pct_change()
            vr = v / v.shift(1).rolling(30).mean()
            up = ret1 > 0
            thin = up & (vr < 1)
            b["cnt5"] = thin.rolling(5).sum()
            b["vr"] = vr; b["up"] = up; b["r1"] = ret1
            b["r5past"] = c / c.shift(5) - 1
            b["upvr"] = np.where(up, np.log(vr), np.nan)
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = np.arange(len(b))
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["win"] = w
            rows.append(b[["coin", "win", "pos", "rc", "cnt5", "vr", "up", "r1", "r5past", "upvr",
                           "f1", "f3", "f5", "f10", "timestamp"]])
    df = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for h in (1, 3, 5, 10):
        g = df[df["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        s = g[g["rc"]].dropna(subset=["ex", "cnt5"])
        for k, gg in s.groupby(s["cnt5"].clip(upper=3)):
            res.append({"h": h, "cnt": k, "n": len(gg), "mean_ex%": gg["ex"].mean() * 100,
                        "t": stats.ttest_1samp(gg["ex"], 0).statistic})
        # single up day volume ratio, terciles
        u = s[s["up"]].dropna(subset=["upvr"])
        if len(u) > 30:
            q = pd.qcut(u["upvr"], 3, labels=["thin", "mid", "heavy"])
            for k, gg in u.groupby(q):
                res.append({"h": h, "cnt": "upday_" + str(k), "n": len(gg),
                            "mean_ex%": gg["ex"].mean() * 100,
                            "t": stats.ttest_1samp(gg["ex"], 0).statistic})
            rr = stats.spearmanr(u["upvr"], u["ex"])
            res.append({"h": h, "cnt": "rho_upvr", "n": len(u), "mean_ex%": rr.correlation * 100, "t": rr.pvalue})
        d = s[~s["up"]]
        res.append({"h": h, "cnt": "downday", "n": len(d), "mean_ex%": d["ex"].mean() * 100,
                    "t": stats.ttest_1samp(d["ex"].dropna(), 0).statistic})
        # past 5d return terciles
        q = pd.qcut(s["r5past"], 3, labels=["lowpast", "midpast", "highpast"])
        for k, gg in s.groupby(q):
            res.append({"h": h, "cnt": "past5_" + str(k), "n": len(gg),
                        "mean_ex%": gg["ex"].mean() * 100, "t": stats.ttest_1samp(gg["ex"], 0).statistic})
    out["by_group"] = pd.DataFrame(res)
    g = df[(df["pos"] % 5 == 0) & df["rc"]].copy()
    drift = df[df["pos"] % 5 == 0].groupby("coin")["f5"].mean()
    g["ex"] = g["f5"] - g["coin"].map(drift)
    g["thin"] = g["cnt5"] >= 1
    out["by_coin_thin_vs_none"] = g.groupby(["coin", "thin"])["ex"].agg(["count", "mean"]).unstack()
    g["year"] = pd.to_datetime(g["timestamp"]).dt.year
    out["by_year"] = g.groupby(["year", "thin"])["ex"].agg(["count", "mean"]).unstack()
    out["rc_share"] = df["rc"].mean()
    out["drift5_rc_all"] = g["f5"].mean()
    return out
