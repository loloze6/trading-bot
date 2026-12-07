def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            idx = np.arange(0, len(b) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr) if allr else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r = c.pct_change()
            sd30 = r.rolling(30).std()
            sd90 = r.rolling(90, min_periods=60).std()
            f = pd.DataFrame(index=b.index)
            f["r1s"] = r / sd30
            f["r3s"] = (c / c.shift(3) - 1) / sd30
            f["r10s"] = (c / c.shift(10) - 1) / sd30
            f["r20s"] = (c / c.shift(20) - 1) / sd30
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            f["clv"] = (c - b["low"]) / rng
            f["clv3"] = (c - b["low"].rolling(3).min()) / (b["high"].rolling(3).max() - b["low"].rolling(3).min())
            f["dist20h"] = (c / b["high"].rolling(20).max() - 1) / sd30
            f["dist60h"] = (c / b["high"].rolling(60, min_periods=40).max() - 1) / sd30
            f["volr"] = b["volume"] / b["volume"].rolling(20).mean()
            f["rngr"] = rng / c / (rng / c).rolling(20).mean()
            f["volratio"] = sd30 / sd90
            f["upshare10"] = (r > 0).rolling(10).mean()
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            ra = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"))
            # age of rising agitated period
            grp = (ra != ra.shift()).cumsum()
            f["age"] = ra.groupby(grp).cumcount()
            f["fc"] = b["forecast"]
            f["ra"] = ra
            idx = np.arange(0, len(b) - H, H)
            fwd = c.values[idx + H] / c.values[idx] - 1
            g = f.iloc[idx].copy()
            g["ex"] = fwd - drift[coin]
            g["coin"] = coin; g["win"] = w
            rows.append(g)
    D = pd.concat(rows)
    R = D[D["ra"]].copy()
    out = {"cases rising agitated": len(R), "mean ex": R["ex"].mean(),
           "t mean ex": stats.ttest_1samp(R["ex"].dropna(), 0).statistic}
    feats = ["r1s","r3s","r10s","r20s","clv","clv3","dist20h","dist60h","volr","rngr","volratio","upshare10","age"]
    tab = []
    for ft in feats:
        x = R[[ft, "ex"]].dropna()
        if len(x) < 50: continue
        q = pd.qcut(x[ft].rank(method="first"), 5, labels=False)
        m = x.groupby(q)["ex"].mean()
        top = x["ex"][q == 4]; bot = x["ex"][q == 0]
        rho, p = stats.spearmanr(x[ft], x["ex"])
        tab.append([ft, len(x)] + list(np.round(m.values * 100, 2)) +
                   [round(stats.ttest_ind(top, bot, equal_var=False).statistic, 2), round(rho, 3), round(p, 4)])
    out["quintiles (ex %, Q1..Q5), t Q5-Q1, spearman"] = pd.DataFrame(
        tab, columns=["feat", "n", "q1", "q2", "q3", "q4", "q5", "tQ5mQ1", "rho", "p"])
    out["by weekday"] = R.groupby("wd")["ex"].agg(["count", "mean"])
    # all regimes for comparison on r3s and clv
    A = D.dropna(subset=["r3s"]).copy()
    A["reg"] = "other"; A.loc[A["ra"], "reg"] = "RA"
    out["r3s spearman other regimes"] = stats.spearmanr(A.loc[~A["ra"], "r3s"], A.loc[~A["ra"], "ex"])[0]
    # book daily returns by weekday in regime
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin))
    DD = pd.concat(dd)
    DD["wd"] = pd.to_datetime(DD["day"]).dt.weekday
    out["book ret by weekday (bps)"] = (DD.groupby("wd")["book_return"].agg(["count", "mean"]).assign(mean=lambda s: s["mean"] * 1e4))
    out["cases by coin"] = R.groupby("coin")["ex"].agg(["count", "mean"])
    return out
