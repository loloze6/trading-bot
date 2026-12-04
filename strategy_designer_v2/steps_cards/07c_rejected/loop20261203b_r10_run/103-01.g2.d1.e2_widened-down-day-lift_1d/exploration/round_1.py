def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]) / b["close"]
            b["rng"] = rng
            b["r20"] = rng.rolling(20, min_periods=20).mean()
            b["wid3"] = rng.rolling(3).mean() / b["r20"] - 1
            b["day1"] = rng / b["r20"]
            b["body"] = b["close"] / b["open"] - 1
            b["ret5p"] = b["close"] / b["close"].shift(5) - 1
            for h in (1, 2, 3, 5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per horizon on non-overlapping grids, all windows
    drift = {}
    for h in (1, 2, 3, 5, 10):
        g = B[(B["pos"] % h == 0)].dropna(subset=[f"f{h}"])
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    cc = B[(B["regime_trend"] == "choppy") & (B["regime_agitation"] == "calm")].dropna(subset=["wid3", "day1"])
    out["n_cc_bars_by_coin"] = cc.groupby("coin").size()
    res = []
    for h in (1, 2, 3, 5, 10):
        g = cc[(cc["pos"] % h == 0)].dropna(subset=[f"f{h}"]).copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        for cond, sub in [("all", g), ("down", g[g["body"] < 0]), ("up", g[g["body"] > 0])]:
            for var in ("wid3", "day1"):
                if len(sub) < 10: continue
                c = stats.spearmanr(sub[var], sub["ex"]).correlation
                q = pd.qcut(sub[var], 3, labels=False, duplicates="drop")
                m = sub.groupby(q)["ex"].mean()
                t = stats.ttest_ind(sub.loc[q == q.max(), "ex"], sub.loc[q == 0, "ex"], equal_var=False).statistic
                res.append({"h": h, "cond": cond, "var": var, "n": len(sub), "rho": round(c, 3),
                            "lo": round(m.iloc[0]*100, 2), "mid": round(m.iloc[1]*100, 2) if len(m) > 2 else np.nan,
                            "hi": round(m.iloc[-1]*100, 2), "t_hi_lo": round(t, 2),
                            "mean_ex": round(sub["ex"].mean()*100, 2),
                            "t_mean": round(stats.ttest_1samp(sub["ex"], 0).statistic, 2)})
    out["tercile_table"] = pd.DataFrame(res)
    # by coin, h=2 and 5, wid3 terciles all days
    res2 = []
    for h in (2, 5):
        g = cc[(cc["pos"] % h == 0)].dropna(subset=[f"f{h}"]).copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        for coin, sub in g.groupby("coin"):
            if len(sub) < 15: continue
            res2.append({"h": h, "coin": coin, "n": len(sub), "mean_ex": round(sub["ex"].mean()*100, 2),
                         "rho_wid3": round(stats.spearmanr(sub["wid3"], sub["ex"]).correlation, 3),
                         "rho_day1": round(stats.spearmanr(sub["day1"], sub["ex"]).correlation, 3),
                         "rho_body": round(stats.spearmanr(sub["body"], sub["ex"]).correlation, 3),
                         "rho_ret5p": round(stats.spearmanr(sub["ret5p"], sub["ex"], nan_policy="omit").correlation, 3)})
    out["by_coin"] = pd.DataFrame(res2)
    # other predictors in cc, all days, horizons
    res3 = []
    for h in (1, 2, 3, 5, 10):
        g = cc[(cc["pos"] % h == 0)].dropna(subset=[f"f{h}", "ret5p"]).copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        for var in ("body", "ret5p"):
            q = pd.qcut(g[var], 3, labels=False)
            m = g.groupby(q)["ex"].mean()
            t = stats.ttest_ind(g.loc[q == 2, "ex"], g.loc[q == 0, "ex"], equal_var=False).statistic
            res3.append({"h": h, "var": var, "n": len(g), "lo": round(m.iloc[0]*100, 2), "mid": round(m.iloc[1]*100, 2),
                         "hi": round(m.iloc[2]*100, 2), "t_hi_lo": round(t, 2)})
    out["other_predictors"] = pd.DataFrame(res3)
    # by year h=2 wid3 on down days
    g = cc[(cc["pos"] % 2 == 0)].dropna(subset=["f2"]).copy()
    g["ex"] = g["f2"] - g["coin"].map(drift[2])
    d = g[g["body"] < 0]
    out["down_by_year_h2"] = d.groupby("year").apply(lambda s: pd.Series({"n": len(s), "mean_ex": s["ex"].mean()*100,
        "rho_wid3": stats.spearmanr(s["wid3"], s["ex"]).correlation if len(s) > 5 else np.nan}))
    return out
