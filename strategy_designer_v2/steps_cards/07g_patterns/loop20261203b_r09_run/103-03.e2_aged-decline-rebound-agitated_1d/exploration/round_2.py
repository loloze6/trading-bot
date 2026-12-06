def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift = np.mean(allr) if allr else np.nan
        sd = np.std(allr, ddof=1) if len(allr) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            fall = (b["regime_trend"] == "falling")
            agit = (b["regime_agitation"] == "agitated")
            age = fa.astype(int).groupby((~fa).cumsum()).cumsum()
            fage = fall.astype(int).groupby((~fall).cumsum()).cumsum()
            aage = agit.astype(int).groupby((~agit).cumsum()).cumsum()
            # stretch starting at window start is left-censored
            first_id = (~fa).cumsum()
            cens = (first_id == 0)
            sma = c.rolling(200, min_periods=200).mean()
            below = (c < sma)
            bage = below.astype(int).groupby((~below).cumsum()).cumsum()
            lowpos = c.rolling(60, min_periods=10).apply(lambda x: len(x) - 1 - np.argmin(x), raw=True)
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "fwd": c.shift(-H) / c - 1 - drift,
                "str": (c.shift(-H) / c - 1 - drift) / sd,
                "age": age, "fage": fage, "aage": aage, "cens": cens, "bage": bage,
                "since_low60": lowpos,
                "depth60": 1 - c / c.rolling(60, min_periods=20).max(),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "fa": fa, "pos": np.arange(len(b)),
                "bk": b["postRebalance_total_value"].shift(-H) / b["postRebalance_total_value"] - 1,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    g = d[d["fa"] & (d["pos"] % H == 0)].dropna(subset=["fwd"]).copy()
    out = {}
    def clus(s, x):
        s = s.dropna(subset=[x])
        X = np.column_stack([np.ones(len(s)), s[x].values])
        y = s["fwd"].values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, ix in s.reset_index(drop=True).groupby("day").groups.items():
            u = (X[ix] * e[ix, None]).sum(0); meat += np.outer(u, u)
        V = XtXi @ meat @ XtXi
        return pd.Series({"n": len(s), "days": s.day.nunique(), "slope": beta[1], "t_clu": beta[1] / np.sqrt(V[1, 1])})
    out["slopes"] = pd.DataFrame({x: clus(g, x) for x in ["age", "fage", "aage", "bage", "since_low60", "depth60"]}).T.round(5)
    out["slopes_uncensored"] = pd.DataFrame({x: clus(g[~g.cens], x) for x in ["age", "bage", "since_low60"]}).T.round(5)
    g["agebin"] = pd.cut(g["age"], [0, 20, 40, 80, 1000])
    out["age_bins"] = g.groupby("agebin", observed=True).agg(n=("fwd", "size"), mean=("fwd", "mean"), strength=("str", "mean"), days=("day", "nunique")).round(4)
    out["age_bins_by_coin"] = g.groupby(["coin", "agebin"], observed=True)["fwd"].agg(["count", "mean"]).round(4)
    out["age_bins_uncens"] = g[~g.cens].groupby("agebin", observed=True)["fwd"].agg(["count", "mean"]).round(4)
    # multivariate age + depth + since_low
    s = g.dropna(subset=["age", "depth60", "since_low60"])
    X = np.column_stack([np.ones(len(s)), s.age, s.depth60, s.since_low60])
    beta, *_ = np.linalg.lstsq(X, s.fwd.values, rcond=None)
    e = s.fwd.values - X @ beta
    XtXi = np.linalg.inv(X.T @ X); meat = np.zeros((4, 4))
    for _, ix in s.reset_index(drop=True).groupby("day").groups.items():
        u = (X[ix] * e[ix, None]).sum(0); meat += np.outer(u, u)
    se = np.sqrt(np.diag(XtXi @ meat @ XtXi))
    out["multi"] = pd.DataFrame({"beta": beta, "t": beta / se}, index=["c", "age", "depth60", "since_low60"]).round(4)
    out["book_5d_by_agebin"] = g.groupby("agebin", observed=True)["bk"].agg(["count", "mean"]).round(4)
    out["censored_share"] = float(g.cens.mean())
    return out
