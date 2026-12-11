def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            f = pd.DataFrame({"coin": coin, "win": w})
            f["pos"] = np.arange(len(b))
            f["fa"] = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            f["r1s"] = (r / sd).values
            f["r3s"] = ((c / c.shift(3) - 1) / (sd * np.sqrt(3))).values
            f["r10s"] = ((c / c.shift(10) - 1) / (sd * np.sqrt(10))).values
            f["r30s"] = ((c / c.shift(30) - 1) / (sd * np.sqrt(30))).values
            rng = (b["high"] - b["low"]).astype(float)
            f["clv"] = ((c - b["low"]) / rng.replace(0, np.nan)).values
            f["rngs"] = ((rng / c.shift(1)) / sd).values
            f["dhi20"] = ((c / c.rolling(20, min_periods=10).max() - 1) / sd).values
            f["dlo20"] = ((c / c.rolling(20, min_periods=10).min() - 1) / sd).values
            v = b["volume"].astype(float)
            f["vol"] = np.log(v / v.rolling(30, min_periods=20).mean()).values
            f["sdratio"] = (r.rolling(7, min_periods=5).std() / sd).values
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            for h in (1, 3, 5, 10):
                f[f"fw{h}"] = (c.shift(-h) / c - 1).values
            f["alloc"] = b["postRebalance_current_allocation"].values
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    out["fa share bars"] = float(A["fa"].mean())
    F = A[A["fa"]]
    res = {}
    feats = ["r1s", "r3s", "r10s", "r30s", "clv", "rngs", "dhi20", "dlo20", "vol", "sdratio"]
    for h in (3, 5, 10):
        G = A[(A["pos"] % h == 0)].copy()
        # demean by coin over all windows on grid
        G[f"ex{h}"] = G[f"fw{h}"] - G.groupby("coin")[f"fw{h}"].transform("mean")
        G = G[G["fa"]]
        for ft in feats:
            d = G[[ft, f"ex{h}"]].dropna()
            if len(d) > 30:
                lr = stats.linregress(d[ft], d[f"ex{h}"])
                res[(ft, h)] = {"n": len(d), "slope": lr.slope, "t": lr.slope / lr.stderr, "corr": lr.rvalue}
    out["slopes FA (excess fwd ret on feature)"] = pd.DataFrame(res).T
    # quintiles for h=5
    h = 5
    G = A[(A["pos"] % h == 0)].copy()
    G["ex"] = G[f"fw{h}"] - G.groupby("coin")[f"fw{h}"].transform("mean")
    G = G[G["fa"]]
    q = {}
    for ft in ["r1s", "r3s", "r10s", "r30s", "clv", "dhi20", "vol", "sdratio"]:
        d = G[[ft, "ex"]].dropna()
        d["q"] = pd.qcut(d[ft], 5, labels=False, duplicates="drop")
        g = d.groupby("q")["ex"].agg(["mean", "count"])
        for k, rr in g.iterrows():
            q[(ft, int(k))] = rr["mean"]
    out["quintile mean excess 5d (FA)"] = pd.Series(q).unstack()
    # weekday 1d on FA, every bar
    F1 = A[A["fa"]].copy()
    F1["ex1"] = F1["fw1"] - A.groupby("coin")["fw1"].transform("mean")[A["fa"]]
    out["weekday 1d excess FA"] = F1.groupby("wd")["ex1"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    # book daily returns in regime by year
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w
            dd.append(d)
    D = pd.concat(dd)
    D["year"] = pd.to_datetime(D["day"]).dt.year
    out["book ret by year"] = D.groupby("year")["book_return"].agg(["mean", "std", "count"])
    out["coin ret by window count FA bars"] = F.groupby("win").size()
    return out
