def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    allrows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            hi30 = c.rolling(30, min_periods=30).max()
            sd30 = r1.rolling(30, min_periods=20).std()
            depth = (c - hi30) / hi30 / sd30
            lo30 = c.rolling(30, min_periods=30).min()
            up = (c - lo30) / lo30 / sd30
            ret5 = c / c.shift(5) - 1
            ret1 = r1
            fwd = c.shift(-H) / c - 1
            fwd3 = c.shift(-3) / c - 1
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "depth": depth, "up": up, "ret5": ret5 / sd30, "ret1": ret1 / sd30,
                               "fwd": fwd, "fwd3": fwd3, "fc": b["forecast"],
                               "alloc": b["postRebalance_current_allocation"],
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday})
            allrows.append(df)
    A = pd.concat(allrows, ignore_index=True)
    drift = A[A.pos % H == 0].groupby("coin")["fwd"].mean()
    A["ex"] = A["fwd"] - A["coin"].map(drift)
    G = A[(A.pos % H == 0)].dropna(subset=["ex", "depth"]).copy()
    G["reg"] = G["trend"].astype(str) + " " + G["agit"].astype(str)
    out = {}
    def summ(g):
        n = len(g); m = g.mean(); s = g.std()
        return pd.Series({"n": n, "mean_ex_%": 100 * m, "t": m / (s / np.sqrt(n)) if n > 2 and s > 0 else np.nan})
    G["dq"] = pd.qcut(G["depth"], 5, labels=["deepest", "q2", "q3", "q4", "nearhigh"])
    out["depth quintile x trend"] = G.groupby(["trend", "dq"], observed=True)["ex"].apply(summ).unstack()
    ch = G[G.trend == "choppy"]
    out["choppy: depth quintile x agitation"] = ch.groupby(["agit", "dq"], observed=True)["ex"].apply(summ).unstack()
    G["uq"] = pd.qcut(G["up"], 5, labels=["nearlow", "u2", "u3", "u4", "farabovelow"])
    out["height above 30d low quintile x trend"] = G.groupby(["trend", "uq"], observed=True)["ex"].apply(summ).unstack()
    G["r5q"] = pd.qcut(G["ret5"], 5, labels=["r5_low", "2", "3", "4", "r5_high"])
    out["5d move (swing units) quintile x trend"] = G.groupby(["trend", "r5q"], observed=True)["ex"].apply(summ).unstack()
    out["regime overall 10d excess"] = G.groupby("reg")["ex"].apply(summ).unstack()
    # choppy: whether the coin came from rising or falling (sign of last 20d vs 200 not available) -> use 60d return
    # book daily returns
    d = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            x = dd.copy(); x["coin"] = coin; x["w"] = w
            d.append(x)
    D = pd.concat(d, ignore_index=True)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book daily ret by window (bps)"] = D.groupby("w")["book_return"].agg(lambda s: 1e4 * s.mean()).to_frame("bps").join(D.groupby("w")["coin_return"].agg(lambda s: 1e4 * s.mean()).to_frame("coin_bps"))
    # trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): T.append(t.assign(coin=coin))
    T = pd.concat(T, ignore_index=True)
    T["fq"] = pd.qcut(T["entry_forecast"].rank(method="first"), 4, labels=["most neg", "2", "3", "least neg"])
    out["trades by entry forecast quartile"] = T.groupby("fq", observed=True)["net_profit_loss_percent"].agg(["count", "mean", "median"])
    out["trades by coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean"])
    # choppy: 3-day reversal after big 1-day moves
    A2 = A[(A.pos % 3 == 0)].dropna(subset=["fwd3", "ret1"]).copy()
    A2["r1q"] = pd.qcut(A2["ret1"], 5, labels=["bigdown", "2", "3", "4", "bigup"])
    out["1d move quintile x trend, next 3d raw %"] = A2.groupby(["trend", "r1q"], observed=True)["fwd3"].apply(summ).unstack()
    return out
