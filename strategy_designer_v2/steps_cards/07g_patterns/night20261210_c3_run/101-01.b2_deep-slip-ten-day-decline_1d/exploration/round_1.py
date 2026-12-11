def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        # coin drift: mean of 10-bar grid returns over all windows (all regimes)
        allg = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                allg.append(c[i + H] / c[i] - 1)
        drift = np.mean(allg) if allg else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            vol30 = r.rolling(30, min_periods=20).std()
            f = pd.DataFrame({
                "ret1z": r / vol30,
                "ret5z": (c / c.shift(5) - 1) / (vol30 * np.sqrt(5)),
                "ret20z": (c / c.shift(20) - 1) / (vol30 * np.sqrt(20)),
                "slip": (c / c.rolling(20, min_periods=10).max() - 1) / vol30,
                "lowdist": (c / c.rolling(20, min_periods=10).min() - 1) / vol30,
                "volratio": vol30 / r.rolling(90, min_periods=40).std(),
                "vol_rel": b["volume"] / b["volume"].rolling(20, min_periods=10).mean(),
                "range_z": ((b["high"] - b["low"]) / c) / vol30,
                "closepos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "upstreak": (r > 0).astype(int).groupby((r <= 0).cumsum()).cumsum(),
            })
            f["fwd"] = c.shift(-H) / c - 1
            f["fwd5"] = c.shift(-5) / c - 1
            f["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            f["coin"] = coin; f["window"] = w; f["drift"] = drift
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            g = f.iloc[list(range(0, len(f) - H, H))]
            rows.append(g)
    D = pd.concat(rows)
    D = D[D["rc"] & D["fwd"].notna()].copy()
    D["unus_short"] = -(D["fwd"] - D["drift"])
    out = {"n_cases": len(D), "mean_short_unusual": D["unus_short"].mean(),
           "mean_total_short": (-D["fwd"]).mean()}
    res = {}
    for col in ["ret1z", "ret5z", "ret20z", "slip", "lowdist", "volratio", "vol_rel", "range_z", "closepos", "upstreak"]:
        d = D[[col, "unus_short", "day"]].dropna()
        if len(d) < 30: continue
        q = pd.qcut(d[col].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        m = d.groupby(q)["unus_short"].agg(["mean", "count"])
        # day-clustered regression t
        x = d[col].values; y = d["unus_short"].values
        X = np.column_stack([np.ones_like(x), x])
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for _, idx in d.groupby("day").indices.items():
            s = (X[idx] * e[idx, None]).sum(0); S += np.outer(s, s)
        G = d["day"].nunique()
        V = XtXi @ S @ XtXi * G / (G - 1)
        res[col] = {"lo": m.loc["lo", "mean"], "mid": m.loc["mid", "mean"], "hi": m.loc["hi", "mean"],
                    "slope_t": beta[1] / np.sqrt(V[1, 1]), "n": len(d), "days": G}
    out["features_short_unusual_terciles"] = pd.DataFrame(res).T
    out["by_weekday"] = D.groupby("wd")["unus_short"].agg(["mean", "count"])
    out["by_coin"] = D.groupby("coin")["unus_short"].agg(["mean", "count"])
    out["by_window"] = D.groupby("window")["unus_short"].agg(["mean", "count"])
    # book daily returns
    bd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w]
            d = d.copy(); d["coin"] = coin; d["window"] = w
            bd.append(d)
    BD = pd.concat(bd)
    BD["wd"] = pd.to_datetime(BD["day"]).dt.weekday
    out["book_by_weekday"] = BD.groupby("wd")["book_return"].agg(["mean", "count"])
    return out
