def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 2
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                rets.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(rets) if rets else 0.0
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c, v = b["open"], b["high"], b["low"], b["close"], b["volume"]
            rng = (h - l)
            mr = rng.shift(1).rolling(30, min_periods=20).mean()
            prev = c.shift(1)
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "ret_r": (c - prev) / mr,
                "cl": (c - l) / rng.replace(0, np.nan),
                "ret5_r": (c / c.shift(5) - 1) / (mr / c),
                "ret10_r": (c / c.shift(10) - 1) / (mr / c),
                "ret20_r": (c / c.shift(20) - 1) / (mr / c),
                "dist_hi20": (c / h.rolling(20).max() - 1) / (mr / c),
                "dist_lo20": (c / l.rolling(20).min() - 1) / (mr / c),
                "range_r": rng / mr,
                "vol_r": v / v.shift(1).rolling(30, min_periods=20).mean(),
                "upsh": (h - np.maximum(o, c)) / mr,
                "losh": (np.minimum(o, c) - l) / mr,
                "upstreak": (c > prev).astype(int).groupby(((c > prev) != (c > prev).shift()).cumsum()).cumsum() * (c > prev),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fwd": c.shift(-H) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "pos": b["postRebalance_current_allocation"],
            })
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            f = f.iloc[::H]
            rows.append(f)
    d = pd.concat(rows)
    d = d[(d.trend == "choppy") & (d.agit == "calm")].dropna(subset=["fwd"])
    d["short_unusual"] = -(d["fwd"] - d["coin"].map(drift))
    out = {"n_cases_regime": len(d), "mean_short_unusual_all": d.short_unusual.mean(),
           "t_all": stats.ttest_1samp(d.short_unusual, 0).statistic}
    res = []
    for feat in ["ret_r", "cl", "ret5_r", "ret10_r", "ret20_r", "dist_hi20", "dist_lo20", "range_r", "vol_r", "upsh", "losh", "upstreak"]:
        x = d[[feat, "short_unusual"]].dropna()
        if len(x) < 30: continue
        q = pd.qcut(x[feat].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        g = x.groupby(q)["short_unusual"]
        rho, p = stats.spearmanr(x[feat], x.short_unusual)
        res.append({"feat": feat, "n": len(x), "lo": g.mean()["lo"], "mid": g.mean()["mid"], "hi": g.mean()["hi"],
                    "t_hi": g.mean()["hi"] / (g.std()["hi"] / np.sqrt(g.count()["hi"])),
                    "t_lo": g.mean()["lo"] / (g.std()["lo"] / np.sqrt(g.count()["lo"])),
                    "spearman": rho, "p": p})
    out["terciles_short_unusual_2d"] = pd.DataFrame(res).set_index("feat").round(4)
    wd = d.groupby("wd")["short_unusual"].agg(["count", "mean", "std"])
    wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["count"]))
    out["weekday"] = wd.round(4)
    cw = d.groupby("coin")["short_unusual"].agg(["count", "mean"])
    out["by_coin"] = cw.round(4)
    out["by_year"] = d.groupby(d.day.dt.year)["short_unusual"].agg(["count", "mean"]).round(4)
    return out
