def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    allret = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            v = b["volume"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({
                "ret30": c / c.shift(30) - 1,
                "ret7": c / c.shift(7) - 1,
                "ret3": c / c.shift(3) - 1,
                "ret1": r1,
                "vol20": r1.rolling(20).std(),
                "rng": (h - l) / c,
                "clpos": (c - l) / (h - l).replace(0, np.nan),
                "dhigh20": c / h.rolling(20).max() - 1,
                "dlow20": c / l.rolling(20).min() - 1,
                "volr": v / v.rolling(20).mean(),
                "fwd7": c.shift(-7) / c - 1,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
            })
            f["rngz"] = f["rng"] / f["rng"].rolling(20).mean()
            f["coin"] = coin; f["w"] = w
            f["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            f["pos"] = b["postRebalance_current_allocation"]
            g = f.iloc[::7].dropna(subset=["fwd7"])
            allret.append(g[["coin", "fwd7"]])
            rows.append(g)
    df = pd.concat(rows)
    drift = pd.concat(allret).groupby("coin")["fwd7"].mean()
    df["ex"] = df["fwd7"] - df["coin"].map(drift)
    ca = df[df["ca"]].copy()
    out = {"n_grid_ca": len(ca), "mean_fwd7_ca": ca["fwd7"].mean(), "mean_ex_ca": ca["ex"].mean(),
           "t_ex_ca": stats.ttest_1samp(ca["ex"], 0).statistic}
    feats = ["ret30", "ret7", "ret3", "ret1", "vol20", "rng", "rngz", "clpos", "dhigh20", "dlow20", "volr"]
    res = []
    for ft in feats:
        d = ca.dropna(subset=[ft])
        if len(d) < 30: continue
        rho, p = stats.spearmanr(d[ft], d["ex"])
        d = d.copy(); d["q"] = pd.qcut(d[ft].rank(method="first"), 3, labels=False)
        m = d.groupby("q")["ex"].mean()
        t = stats.ttest_ind(d[d.q == 2]["ex"], d[d.q == 0]["ex"], equal_var=False).statistic
        res.append({"feat": ft, "n": len(d), "rho": rho, "p": p, "lowT": m.get(0), "midT": m.get(1), "highT": m.get(2), "t_hi_lo": t})
    out["features_vs_excess_ca"] = pd.DataFrame(res)
    out["by_weekday_ca"] = ca.groupby("wd")["ex"].agg(["count", "mean"])
    out["by_coin_ca"] = ca.groupby("coin")["ex"].agg(["count", "mean"])
    # whole-sample feature check for comparison
    res2 = []
    for ft in feats:
        d = df.dropna(subset=[ft])
        rho, p = stats.spearmanr(d[ft], d["ex"])
        res2.append({"feat": ft, "n": len(d), "rho": rho, "p": p})
    out["features_all"] = pd.DataFrame(res2)
    return out
