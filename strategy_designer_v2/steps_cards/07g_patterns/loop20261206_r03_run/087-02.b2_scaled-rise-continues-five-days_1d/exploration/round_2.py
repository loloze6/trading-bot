def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    drift = {}
    rows = []
    for coin, wins in data["bars"].items():
        for H in (2, 5, 10):
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(b) - H, H)
                allr += list(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = np.mean(allr) if allr else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd30 = r.rolling(30).std()
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            r3s = (c / c.shift(3) - 1) / sd30
            lo3 = b["low"].rolling(3).min(); hi3 = b["high"].rolling(3).max()
            clv3 = (c - lo3) / (hi3 - lo3)
            for H in (2, 5, 10):
                idx = np.arange(0, len(b) - H, H)
                fwd = c.values[idx + H] / c.values[idx] - 1
                g = pd.DataFrame({"r3s": r3s.values[idx], "clv3": clv3.values[idx],
                                  "fc": b["forecast"].values[idx], "ra": ra.values[idx],
                                  "ex": fwd - drift[(coin, H)], "H": H, "coin": coin, "win": w,
                                  "year": pd.to_datetime(b["timestamp"]).dt.year.values[idx]})
                rows.append(g)
    D = pd.concat(rows)
    R = D[D["ra"]].dropna(subset=["r3s"])
    tab = []
    for H in (2, 5, 10):
        x = R[R["H"] == H]
        q = pd.qcut(x["r3s"].rank(method="first"), 3, labels=False)
        m = x.groupby(q)["ex"].mean() * 100
        rho, p = stats.spearmanr(x["r3s"], x["ex"])
        tab.append([H, len(x)] + list(np.round(m.values, 2)) + [round(rho, 3), round(p, 4)])
    out["r3s terciles by horizon (ex %)"] = pd.DataFrame(tab, columns=["H", "n", "t1", "t2", "t3", "rho", "p"])
    x = R[R["H"] == 5].copy()
    x["top"] = x["r3s"] > x["r3s"].quantile(0.8)
    out["top r3s quintile by coin"] = x[x["top"]].groupby("coin")["ex"].agg(["count", "mean"])
    out["top r3s quintile by year"] = x[x["top"]].groupby("year")["ex"].agg(["count", "mean"])
    # positions: book daily return by position size and in regime
    dd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            gain = b["postRebalance_current_allocation"] * (b["close"].shift(-1) / b["close"] - 1)
            dd.append(pd.DataFrame({"alloc": b["postRebalance_current_allocation"], "gain": gain,
                                    "fc": b["forecast"]}).dropna())
    P = pd.concat(dd)
    P = P[P["alloc"] > 0]
    q = pd.qcut(P["fc"].rank(method="first"), 4, labels=False)
    out["bar gain by forecast quartile (bps, overlapping)"] = P.groupby(q)["gain"].agg(["count", "mean"]).assign(mean=lambda s: s["mean"] * 1e4)
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            T.append(t.assign(coin=coin))
    T = pd.concat(T)
    T["days"] = T["duration_minutes"] / 1440
    out["trades"] = pd.Series({"n": len(T), "mean net %": T["net_profit_loss_percent"].mean(),
                               "median days": T["days"].median(), "win share": (T["net_profit_loss_percent"] > 0).mean(),
                               "t net": stats.ttest_1samp(T["net_profit_loss_percent"], 0).statistic})
    qt = pd.qcut(T["entry_forecast"].rank(method="first"), 3, labels=False)
    out["trade net % by entry forecast tercile"] = T.groupby(qt)["net_profit_loss_percent"].agg(["count", "mean"])
    return out
