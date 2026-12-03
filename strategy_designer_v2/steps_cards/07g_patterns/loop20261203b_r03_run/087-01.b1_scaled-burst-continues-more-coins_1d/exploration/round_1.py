def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30).std()
            b["s3"] = (c / c.shift(3) - 1) / (sd30 * np.sqrt(3))
            b["s1"] = r1 / sd30
            b["s10"] = (c / c.shift(10) - 1) / (sd30 * np.sqrt(10))
            b["s20"] = (c / c.shift(20) - 1) / (sd30 * np.sqrt(20))
            hi20 = b["high"].astype(float).rolling(20).max()
            lo20 = b["low"].astype(float).rolling(20).min()
            b["pos20"] = (c - lo20) / (hi20 - lo20)
            b["dd20"] = (c / hi20 - 1) / sd30
            rng = (b["high"] - b["low"]).astype(float)
            b["clv"] = (c - b["low"]) / rng.replace(0, np.nan)
            b["wrng"] = (rng / c) / sd30
            b["volr"] = b["volume"] / b["volume"].rolling(20).mean()
            b["sdchg"] = sd30 / r1.rolling(90).std()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["w"] = w; b["pos"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    out["ra share"] = float(B["ra"].mean())
    res = []
    for h in (3, 5, 10):
        g = B[(B["pos"] % h == 0)].copy()
        drift = g.groupby("coin")[f"f{h}"].transform("mean")
        g["ex"] = g[f"f{h}"] - drift
        g = g[g["ra"]]
        for f in ["s1", "s3", "s10", "s20", "pos20", "dd20", "clv", "wrng", "volr", "sdchg"]:
            d = g[[f, "ex"]].dropna()
            if len(d) < 30: continue
            rho, p = stats.spearmanr(d[f], d["ex"])
            q = pd.qcut(d[f], 3, labels=False, duplicates="drop")
            m = d.groupby(q)["ex"].mean()
            res.append(dict(h=h, feat=f, n=len(d), rho=rho, p=p,
                            low=m.iloc[0], mid=m.iloc[1] if len(m) > 2 else np.nan, high=m.iloc[-1]))
        if h == 3:
            wdm = g.groupby("wd")["ex"].agg(["mean", "count"])
            out["ex3 by weekday (ra grid)"] = wdm
            out["ex3 by coin (ra grid)"] = g.groupby("coin")["ex"].agg(["mean", "count"])
            out["ex3 by year"] = g.groupby(pd.to_datetime(g["timestamp"]).dt.year)["ex"].agg(["mean", "count"])
    out["features vs excess fwd (rising agitated grid)"] = pd.DataFrame(res).round(4)
    # book daily
    D = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            d = d.copy(); d["coin"] = coin; D.append(d)
    D = pd.concat(D)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book ret by weekday"] = D.groupby("wd")["book_return"].agg(["mean", "count"])
    # trades
    T = []
    for coin, ws in data["trades"].items():
        for w, t in ws.items():
            T.append(t)
    T = pd.concat(T)
    T["dur_d"] = T["duration_minutes"] / 1440
    out["trades"] = pd.DataFrame({"n": [len(T)], "mean_net": [T["net_profit_loss_percent"].mean()],
                                  "win": [(T["net_profit_loss_percent"] > 0).mean()],
                                  "med_dur_d": [T["dur_d"].median()]})
    q = pd.qcut(T["entry_forecast"], 3, labels=False, duplicates="drop")
    out["trades by entry fc tercile"] = T.groupby(q)["net_profit_loss_percent"].agg(["mean", "count"])
    return out
