def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        # holding drift: mean non-overlapping 5-bar return over all windows
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; op = b["open"]
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            # age of falling agitated stretch inside window
            age = fa.astype(int).groupby((~fa).cumsum()).cumsum()
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "fwd": c.shift(-H) / c - 1 - drift,
                "fwd1": c.shift(-1) / c - 1,
                "r1z": r1 / vol20,
                "r5": c / c.shift(5) - 1,
                "r20": c / c.shift(20) - 1,
                "depth60": 1 - c / c.rolling(60, min_periods=20).max(),
                "rise_off_low20": c / c.rolling(20, min_periods=10).min() - 1,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "width": ((hi - lo) / c) / ((hi - lo) / c).rolling(20).mean(),
                "vol20": vol20,
                "volu": b["volume"] / b["volume"].rolling(20).mean(),
                "age": age,
                "fc": b["forecast"],
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "fa": fa,
                "pos": np.arange(len(b)),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    g = d[d["fa"] & (d["pos"] % H == 0)].dropna(subset=["fwd"])
    out = {"cases_by_coin": g.groupby("coin")["fwd"].agg(["count", "mean"]),
           "all_cases": pd.Series({"n": len(g), "mean": g.fwd.mean(),
                                   "t": stats.ttest_1samp(g.fwd, 0).statistic,
                                   "days": g.day.nunique()})}
    res = []
    for f in ["r1z", "r5", "r20", "depth60", "rise_off_low20", "clv", "width", "vol20", "volu", "age", "fc"]:
        s = g.dropna(subset=[f])
        if len(s) < 30: continue
        rho, p = stats.spearmanr(s[f], s["fwd"])
        q = pd.qcut(s[f].rank(method="first"), 4, labels=False)
        m = s.groupby(q)["fwd"].mean()
        lo_, hi_ = s.fwd[q == 0], s.fwd[q == 3]
        tt = stats.ttest_ind(hi_, lo_, equal_var=False).statistic
        res.append({"feat": f, "n": len(s), "rho": rho, "p": p, "q1": m.get(0), "q2": m.get(1),
                    "q3": m.get(2), "q4": m.get(3), "t_q4_q1": tt})
    out["features"] = pd.DataFrame(res).set_index("feat").round(4)
    out["weekday"] = g.groupby("wd")["fwd"].agg(["count", "mean"]).round(4)
    out["by_window"] = g.groupby("win")["fwd"].agg(["count", "mean"]).round(4)
    # all in-regime days, 1-day forward, by weekday (overlap free at h=1)
    a = d[d["fa"]].dropna(subset=["fwd1"])
    out["wd_1d_all"] = a.groupby("wd")["fwd1"].agg(["count", "mean"]).round(4)
    return out
