def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        coinrows = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "z1": r1 / sd30,
                "z5": (c / c.shift(5) - 1) / (sd30 * np.sqrt(5)),
                "z20": (c / c.shift(20) - 1) / (sd30 * np.sqrt(20)),
                "dist30": (c / c.rolling(30).mean() - 1) / sd30,
                "rngpos20": (c - b["low"].rolling(20).min()) / (b["high"].rolling(20).max() - b["low"].rolling(20).min()),
                "clv": (c - b["low"]) / (b["high"] - b["low"]),
                "volr": b["volume"] / b["volume"].rolling(30, min_periods=20).mean(),
                "volchg": sd30 / r1.rolling(90, min_periods=60).std(),
                "upruns": (r1 > 0).astype(int).groupby(((r1 > 0) != (r1 > 0).shift()).cumsum()).cumsum() * (r1 > 0),
                "fwd": c.shift(-H) / c - 1,
                "fwd10": c.shift(-10) / c - 1,
                "reg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "pos": np.arange(len(b)),
            })
            f = f[(f["pos"] % H == 0)]
            coinrows.append(f)
        cf = pd.concat(coinrows)
        cf["drift"] = cf["fwd"].mean()
        cf["drift10"] = cf.loc[cf["pos"] % 10 == 0, "fwd10"].mean()
        rows.append(cf)
    A = pd.concat(rows).dropna(subset=["fwd"])
    A["ex"] = A["fwd"] - A["drift"]
    R = A[A["reg"]].copy()
    out = {"n_grid_regime": len(R), "mean_ex_regime": R["ex"].mean(), "t_ex_regime": stats.ttest_1samp(R["ex"], 0).statistic}
    feats = ["z1", "z5", "z20", "dist30", "rngpos20", "clv", "volr", "volchg", "upruns"]
    summ = []
    for ft in feats:
        d = R.dropna(subset=[ft])
        q = pd.qcut(d[ft].rank(method="first"), 5, labels=False)
        m = d.groupby(q)["ex"].mean()
        rho, p = stats.spearmanr(d[ft], d["ex"])
        sl = stats.linregress(d[ft].clip(d[ft].quantile(.01), d[ft].quantile(.99)), d["ex"])
        top = d[q == 4]["ex"]; bot = d[q == 0]["ex"]
        summ.append({"feat": ft, "n": len(d), "q1": m.iloc[0], "q2": m.iloc[1], "q3": m.iloc[2], "q4": m.iloc[3], "q5": m.iloc[4],
                     "t_q5": stats.ttest_1samp(top, 0).statistic, "rho": rho, "t_slope": sl.slope / sl.stderr})
    out["features_rising_calm_5d_excess"] = pd.DataFrame(summ)
    out["weekday"] = R.groupby("wd")["ex"].agg(["mean", "count"])
    out["by_year_window"] = R.groupby("win")["ex"].agg(["mean", "count"])
    # same features in all other regimes for contrast
    O = A[~A["reg"]]
    s2 = []
    for ft in feats:
        d = O.dropna(subset=[ft])
        rho, p = stats.spearmanr(d[ft], d["ex"])
        s2.append({"feat": ft, "n": len(d), "rho": rho, "p": p})
    out["features_other_regimes"] = pd.DataFrame(s2)
    # book on regime days
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bk.append(d.assign(coin=coin, win=w))
    D = pd.concat(bk)
    out["book_daily_mean_by_window"] = D.groupby("win")["book_return"].agg(["mean", "count"])
    return out
