def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = {}
        for w, b in wins.items():
            c = b["close"].values
            for h in (3, 5, 10):
                idx = np.arange(0, len(b) - h, h)
                allr.setdefault(h, []).extend(list(c[idx + h] / c[idx] - 1))
        cm = {h: np.mean(v) for h, v in allr.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = b["high"] - b["low"]
            b["rr"] = rng / rng.rolling(20, min_periods=20).mean() - 1
            b["dret"] = b["close"] / b["close"].shift(1) - 1
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["uw"] = (b["high"] - b[["open", "close"]].max(axis=1)) / rng.replace(0, np.nan)
            b["lw"] = (b[["open", "close"]].min(axis=1) - b["low"]) / rng.replace(0, np.nan)
            b["rr5"] = rng.rolling(5).mean() / rng.rolling(20, min_periods=20).mean() - 1
            b["rr3"] = rng.rolling(3).mean() / rng.rolling(20, min_periods=20).mean() - 1
            c = b["close"].values; n = len(b)
            for h in (3, 5, 10):
                f = np.full(n, np.nan); f[: n - h] = c[h:] / c[: n - h] - 1
                b[f"f{h}"] = f - cm[h]
                b[f"g{h}"] = (np.arange(n) % h) == 0
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    cc = df[(df.regime_trend == "choppy") & (df.regime_agitation == "calm")].copy()
    out = {}
    def slope_t(x, y, t):
        d = pd.DataFrame({"x": x.values, "y": y.values, "t": t.values}).dropna()
        X = np.column_stack([np.ones(len(d)), d.x.values])
        beta = np.linalg.lstsq(X, d.y.values, rcond=None)[0]
        e = d.y.values - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = pd.DataFrame(X * e[:, None]).groupby(d.t.values).sum().values
        G = len(S); V = XtXi @ (S.T @ S) @ XtXi * G / max(G - 1, 1)
        return beta[1], beta[1] / np.sqrt(V[1, 1]), len(d)
    res = []
    for h in (3, 5, 10):
        g = cc[cc[f"g{h}"]]
        for f in ["rr", "rr3", "rr5", "clv", "lw", "uw", "dret"]:
            b, t, n = slope_t(g[f], g[f"f{h}"], g["timestamp"])
            res.append({"h": h, "feat": f, "slope": round(b, 4), "t": round(t, 2), "n": n})
    out["slopes cc grid"] = pd.DataFrame(res)
    # rr by coin, 5-grid, mean of f5 for rr>0 minus rr<=0
    g = cc[cc.g5 & cc.rr.notna()]
    bc = g.groupby(["coin", g.rr > 0])["f5"].agg(["mean", "count"]).round(4)
    out["coin x wide f5"] = bc
    # all-bar (overlapping) rr quintile for f5, means only (info)
    s = cc[["rr", "f5"]].dropna()
    out["rr quintile f5 all bars (overlapping, info)"] = s.groupby(pd.qcut(s.rr, 5, labels=False))["f5"].agg(["mean", "count"]).round(4)
    # book: trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin))
    if tr:
        T = pd.concat(tr)
        T["days"] = T.duration_minutes / 1440
        out["trades"] = pd.DataFrame({"n": [len(T)], "mean net%": [T.net_profit_loss_percent.mean()],
                                      "median days": [T.days.median()], "win share": [(T.net_profit_loss_percent > 0).mean()],
                                      "t net": [stats.ttest_1samp(T.net_profit_loss_percent, 0).statistic]}).round(3)
        T["fq"] = pd.qcut(T.entry_forecast.rank(method="first"), 3, labels=False)
        out["trades by entry forecast tercile"] = T.groupby("fq")["net_profit_loss_percent"].agg(["mean", "count"]).round(3)
    return out
