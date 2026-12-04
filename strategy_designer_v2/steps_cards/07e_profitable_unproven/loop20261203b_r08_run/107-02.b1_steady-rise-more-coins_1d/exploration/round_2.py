def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; trades = data["trades"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True).copy()
            b["coin"] = c; b["win"] = w; b["pos"] = np.arange(len(b))
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            for h in (5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["past20"] = b["close"] / b["close"].shift(20) - 1
            d = b["close"].pct_change()
            b["upshare20"] = (d > 0).astype(float).rolling(20).mean()
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            run = (b["rc"] != b["rc"].shift()).cumsum()
            b["age"] = b.groupby(run).cumcount()
            # days since trend became rising (rising run age)
            rr = (b["regime_trend"] == "rising")
            run2 = (rr != rr.shift()).cumsum()
            b["rise_age"] = b.groupby(run2).cumcount()
            b["alloc"] = b["postRebalance_current_allocation"].fillna(0)
            b["gain"] = b["alloc"] * b["r1"]
            b["steady"] = b.get("debug_info.components.steadiness.last_history_value")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    def grid(h):
        allg = B[(B.pos % h == 0) & B[f"f{h}"].notna()]
        mu = allg.groupby("coin")[f"f{h}"].mean()
        g = allg[allg.rc].copy()
        g["ex"] = g[f"f{h}"] - g.coin.map(mu)
        return g
    for h in (5, 10):
        g = grid(h).dropna(subset=["past20"])
        res = {}
        for v in ["past20", "steady", "upshare20", "age", "rise_age"]:
            gg = g.dropna(subset=[v])
            r = stats.linregress(gg[v], gg["ex"])
            res[v] = {"n": len(gg), "slope": r.slope, "t": r.slope / r.stderr, "corr": r.rvalue}
        out[f"rc grid h{h}: univariate slopes of excess"] = pd.DataFrame(res).T
        # joint regression past20 + steady
        gg = g.dropna(subset=["steady"])
        X = np.column_stack([np.ones(len(gg)), gg["past20"], gg["steady"].fillna(0)])
        beta, *_ = np.linalg.lstsq(X, gg["ex"].values, rcond=None)
        resid = gg["ex"].values - X @ beta
        s2 = resid @ resid / (len(gg) - 3)
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        out[f"rc grid h{h}: joint past20+steady"] = pd.DataFrame({"beta": beta, "t": beta / se}, index=["const", "past20", "steady"])
        g["pq"] = pd.qcut(g["past20"].rank(method="first"), 3, labels=False)
        g["aq"] = pd.cut(g["age"], [-1, 20, 40, 2000])
        out[f"rc grid h{h}: past20 tercile x age"] = g.groupby(["pq", "aq"], observed=True).agg(n=("ex", "size"), past20=("past20", "mean"), ex=("ex", "mean"), tot=(f"f{h}", "mean"))
        out[f"rc grid h{h}: by coin age20-40"] = g[(g.age > 20) & (g.age <= 40)].groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"))
    # daily gain in age 20-40 by coin and window
    R = B[B.rc & B.r1.notna()]
    A = R[(R.age > 20) & (R.age <= 40)]
    out["daily gain age20-40 by coin/window"] = A.groupby(["coin", "win"]).agg(days=("gain", "size"), inpos=("alloc", lambda x: (x > 0).sum()), gain=("gain", "sum"), coin_r=("r1", "mean"), past20=("past20", "mean"))
    # coin return per day by rc age across all rc bars (not just positions), and by past20 tercile
    R2 = R.copy(); R2["pq"] = pd.qcut(R2["past20"].rank(method="first"), 3, labels=False)
    out["rc daily coin return by past20 tercile"] = R2.groupby("pq").agg(days=("r1", "size"), past20=("past20", "mean"), r1=("r1", "mean"), inpos=("alloc", lambda x: (x > 0).mean()), gain=("gain", "sum"))
    # top trades
    T = pd.concat([t.assign(coin=c, win=w) for c in trades for w, t in trades[c].items() if len(t)], ignore_index=True)
    T = T.sort_values("net_profit_loss_percent", ascending=False)
    T["days"] = T["duration_minutes"] / 1440
    out["top 10 trades"] = T.head(10)[["coin", "win", "net_profit_loss_percent", "days", "entry_forecast"]].reset_index(drop=True)
    out["trades by coin"] = T.groupby("coin").agg(n=("net_profit_loss_percent", "size"), sum=("net_profit_loss_percent", "sum"), med=("net_profit_loss_percent", "median"))
    return out
