def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    recs = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; rng = (b["high"] - b["low"]) / c; mr = rng.rolling(30).mean()
            fa = (b.regime_trend == "falling") & (b.regime_agitation == "agitated")
            age = np.zeros(len(b)); run = 0
            for i, f in enumerate(fa):
                run = run + 1 if f else 0
                age[i] = run
            b["age"] = age; b["fa"] = fa
            b["s60"] = (c / c.shift(60) - 1) / mr
            b["s5"] = (c / c.shift(5) - 1) / mr
            b["upday_streak"] = (c.diff() > 0).astype(int).groupby((c.diff() <= 0).cumsum()).cumsum()
            b["dhi60"] = (c / c.rolling(60).max() - 1) / mr
            for h in [1, 3, 5, 10]:
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            recs.append(b)
    B = pd.concat(recs)
    res = {}
    for h in [1, 3, 5, 10]:
        G = B[B.pos % h == 0].dropna(subset=[f"f{h}"])
        drift = G.groupby("coin")[f"f{h}"].mean()
        G = G[G.fa].copy()
        G["u"] = -(G[f"f{h}"] - G["coin"].map(drift))
        res[h] = {"n": len(G), "mean": G["u"].mean(), "t": G["u"].mean() / (G["u"].std() / np.sqrt(len(G)))}
        if h == 5:
            G5 = G
    out["short_unusual_by_horizon"] = pd.DataFrame(res).T
    G = G5
    for col in ["age", "s60", "s5", "upday_streak", "dhi60"]:
        x = G.dropna(subset=[col]).copy()
        x["bin"] = pd.qcut(x[col].rank(method="first"), 4, labels=False)
        r = x.groupby("bin")["u"].agg(["count", "mean", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        r["lo"] = x.groupby("bin")[col].min(); r["hi"] = x.groupby("bin")[col].max()
        r["rho"] = stats.spearmanr(x[col], x["u"]).correlation
        out["h5_bin_" + col] = r.drop(columns="std")
    # book: trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            T.append(t)
    T = pd.concat(T) if T else pd.DataFrame()
    if len(T):
        T["absf"] = T["entry_forecast"].abs()
        T["q"] = pd.qcut(T["absf"].rank(method="first"), 3, labels=False)
        out["trades_by_forecast_tercile"] = T.groupby("q")["net_profit_loss_percent"].agg(["count", "mean", "median"])
        out["trades_overall"] = T["net_profit_loss_percent"].agg(["count", "mean", "median"])
    return out
