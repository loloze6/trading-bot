def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean returns per horizon over all windows (non-overlapping)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            v = b["volume"].astype(float); c = b["close"].astype(float)
            short = v.rolling(7).mean()
            long_ = v.shift(7).rolling(30).mean()
            ratio = short / long_
            r3 = v.rolling(3).mean() / long_
            ret7 = c / c.shift(7) - 1
            for i in range(len(b)):
                d = {"coin": coin, "w": w, "i": i, "ratio": ratio.iloc[i], "r3": r3.iloc[i],
                     "ratio_prev7": ratio.iloc[i-7] if i >= 7 else np.nan,
                     "ret7": ret7.iloc[i],
                     "rc": (b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "calm")}
                for h in (1, 2, 5, 10):
                    d[f"f{h}"] = c.iloc[i+h] / c.iloc[i] - 1 if i + h < len(b) else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    res = []
    for h in (1, 2, 5, 10):
        g = df[(df["i"] % h == 0)].dropna(subset=[f"f{h}"])
        mean_h = g.groupby("coin")[f"f{h}"].mean()
        sd_h = g.groupby("coin")[f"f{h}"].std()
        s = g[g["rc"]].dropna(subset=["ratio"]).copy()
        s["ex"] = s[f"f{h}"] - s["coin"].map(mean_h)
        s["q"] = pd.qcut(s["ratio"], 5, labels=False)
        for q, gg in s.groupby("q"):
            t = gg["ex"].mean() / (gg["ex"].std() / np.sqrt(len(gg)))
            res.append({"h": h, "quint": q, "ratio_mean": gg["ratio"].mean(), "n": len(gg),
                        "ex_mean%": 100 * gg["ex"].mean(), "t": t, "up_share": (gg[f"f{h}"] > 0).mean()})
        out[f"corr_ratio_ex_h{h}"] = float(stats.spearmanr(s["ratio"], s["ex"], nan_policy="omit")[0])
        # thin vs not in rc
        thin = s[s["ratio"] < 1]["ex"]; nt = s[s["ratio"] >= 1]["ex"]
        out[f"thin_minus_not_h{h}_%"] = f"{100*(thin.mean()-nt.mean()):.3f} t={stats.ttest_ind(thin, nt, equal_var=False)[0]:.2f} n={len(thin)}/{len(nt)}"
    out["quintiles_rising_calm"] = pd.DataFrame(res)
    # h=2 details: thin cases by coin, by year? window; onset vs persistent; recent return
    g = df[(df["i"] % 2 == 0)].dropna(subset=["f2"])
    m2 = g.groupby("coin")["f2"].mean()
    s = g[g["rc"] & (g["ratio"] < 1)].copy()
    s["ex"] = s["f2"] - s["coin"].map(m2)
    def agg(x):
        return pd.Series({"n": len(x), "ex%": 100 * x["ex"].mean(),
                          "t": x["ex"].mean() / (x["ex"].std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out["thin_by_coin_h2"] = s.groupby("coin").apply(agg)
    out["thin_by_window_h2"] = s.groupby("w").apply(agg)
    s["onset"] = np.where(s["ratio_prev7"] >= 1, "onset", "persistent")
    out["thin_onset_h2"] = s.groupby("onset").apply(agg)
    s["r7q"] = pd.qcut(s["ret7"], 3, labels=["low7", "mid7", "high7"])
    out["thin_by_ret7_h2"] = s.groupby("r7q").apply(agg)
    s["r3q"] = pd.qcut(s["r3"], 3, labels=["r3thin", "r3mid", "r3thick"])
    out["thin_by_last3vol_h2"] = s.groupby("r3q").apply(agg)
    return out
