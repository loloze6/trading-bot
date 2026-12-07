def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    eng = {"forecast>0 bars": 0, "regime mean_reversion bars": 0, "fa bars all": 0, "fa bars with 30d history": 0, "total bars": 0}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lo, hi, cl = b["low"], b["high"], b["close"]
            eng["total bars"] += len(b)
            eng["forecast>0 bars"] += int((b["forecast"] > 0).sum())
            eng["regime mean_reversion bars"] += int((b["regime"] == "mean_reversion").sum())
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            eng["fa bars all"] += int(fa.sum())
            prior_min = lo.shift(1).rolling(30, min_periods=30).min()
            eng["fa bars with 30d history"] += int((fa & prior_min.notna()).sum())
            lo30 = lo.rolling(30, min_periods=30).min()
            hi30 = hi.rolling(30, min_periods=30).max()
            pos30 = (cl - lo30) / (hi30 - lo30)  # 0 = at 30d low
            dist_low = cl / prior_min - 1
            rng = (hi - lo).replace(0, np.nan)
            loc = (hi - cl) / rng
            r1 = cl.pct_change(); r5 = cl / cl.shift(5) - 1; r20 = cl / cl.shift(20) - 1
            for i in range(0, len(b), 5):  # non-overlapping grid
                if not fa.iloc[i] or i + 5 >= len(b):
                    continue
                rows.append({"coin": coin, "win": w, "day": str(pd.to_datetime(b["timestamp"].iloc[i]).date()),
                             "year": pd.to_datetime(b["timestamp"].iloc[i]).year,
                             "f5": cl.iloc[i + 5] / cl.iloc[i] - 1, "pos30": pos30.iloc[i], "dist_low": dist_low.iloc[i],
                             "loc": loc.iloc[i], "r1": r1.iloc[i], "r5": r5.iloc[i], "r20": r20.iloc[i]})
    df = pd.DataFrame(rows)
    drift = {}
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            c = b["close"].values
            rs += [c[k + 5] / c[k] - 1 for k in range(0, len(c) - 5, 5)]
        drift[coin] = np.mean(rs)
    df["u5"] = df["f5"] - df["coin"].map(drift)
    out = {"engine counts": pd.Series(eng)}
    def summ(s):
        g = s.groupby("day")["u5"].sum()
        return pd.Series({"n": len(s), "days": s.day.nunique(), "mean_u5": s.u5.mean(), "mean_f5": s.f5.mean(),
                          "t_day": s.u5.sum() / np.sqrt((g ** 2).sum()) if len(s) > 1 else np.nan})
    out["all FA grid 5d"] = summ(df)
    sp = {}
    for k in ["pos30", "dist_low", "loc", "r1", "r5", "r20"]:
        s = df.dropna(subset=[k])
        rho, p = stats.spearmanr(s[k], s["u5"])
        sp[k] = {"rho": rho, "p": p, "n": len(s)}
    out["spearman u5 on FA grid"] = pd.DataFrame(sp).T
    for k, labs in [("pos30", ["near 30d low", "mid", "near 30d high"]), ("r5", ["fell most 5d", "mid", "fell least 5d"]),
                    ("r20", ["fell most 20d", "mid", "fell least 20d"]), ("loc", ["close high", "mid", "close low"])]:
        s = df.dropna(subset=[k]).copy()
        s["q"] = pd.qcut(s[k], 3, labels=labs)
        out[f"by {k} tercile"] = s.groupby("q").apply(summ)
    out["FA by coin"] = df.groupby("coin").apply(summ)
    out["FA by year"] = df.groupby("year").apply(summ)
    out["FA by window"] = df.groupby("win").apply(summ)
    return out
