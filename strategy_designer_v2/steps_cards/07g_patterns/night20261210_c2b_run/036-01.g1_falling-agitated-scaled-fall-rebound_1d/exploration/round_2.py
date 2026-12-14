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
            f = pd.DataFrame(index=np.arange(len(b)))
            f["coin"] = coin; f["win"] = w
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
            v = b["volume"].astype(float).replace(0, np.nan)
            f["vol"] = np.log(v / v.rolling(30, min_periods=20).mean()).values
            f["sdratio"] = (r.rolling(7, min_periods=5).std() / sd).values
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            for h in (1, 3, 5, 10):
                f[f"fw{h}"] = (c.shift(-h) / c - 1).values
            f["fc"] = b["forecast"].astype(float).values
            f["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    out["fa share bars"] = float(A["fa"].mean())
    feats = ["r1s", "r3s", "r10s", "r30s", "clv", "rngs", "dhi20", "dlo20", "vol", "sdratio"]
    res = {}
    for h in (3, 5, 10):
        G = A[(A["pos"] % h == 0)].copy()
        G["ex"] = G[f"fw{h}"] - G.groupby("coin")[f"fw{h}"].transform("mean")
        G = G[G["fa"]]
        for ft in feats:
            d = G[[ft, "ex"]].replace([np.inf, -np.inf], np.nan).dropna()
            if len(d) > 30:
                lr = stats.linregress(d[ft], d["ex"])
                res[f"{ft}_h{h}"] = {"n": len(d), "slope": lr.slope, "t": lr.slope / lr.stderr}
    out["slopes FA"] = pd.DataFrame(res).T
    for h in (3, 10):
        G = A[(A["pos"] % h == 0)].copy()
        G["ex"] = G[f"fw{h}"] - G.groupby("coin")[f"fw{h}"].transform("mean")
        G = G[G["fa"]]
        q = {}
        for ft in ["r1s", "r10s", "r30s", "clv", "dhi20", "dlo20", "vol", "sdratio"]:
            d = G[[ft, "ex"]].replace([np.inf, -np.inf], np.nan).dropna().copy()
            try:
                d["q"] = pd.qcut(d[ft], 5, labels=False, duplicates="drop")
            except Exception:
                continue
            g = d.groupby("q")["ex"].agg(["mean", "count", "std"])
            for k, rr in g.iterrows():
                q[(ft, int(k))] = round(rr["mean"] * 100, 2)
            q[(ft, "n")] = len(d)
        out[f"quintile mean excess % h{h} FA"] = pd.Series(q).unstack()
    A["ex1"] = A["fw1"] - A.groupby("coin")["fw1"].transform("mean")
    F1 = A[A["fa"]]
    out["weekday 1d excess FA"] = F1.groupby("wd")["ex1"].agg(
        ["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(s.count())])
    # by window: 10d slope of r30s in FA
    G = A[(A["pos"] % 10 == 0)].copy()
    G["ex"] = G["fw10"] - G.groupby("coin")["fw10"].transform("mean")
    G = G[G["fa"]].dropna(subset=["ex", "r30s"])
    G["yr_half"] = G["win"]
    out["r30s low vs high by window (10d ex mean, n)"] = G.groupby("win").apply(
        lambda d: pd.Series({"n": len(d), "lowhalf": d.loc[d.r30s <= d.r30s.median(), "ex"].mean(),
                             "highhalf": d.loc[d.r30s > d.r30s.median(), "ex"].mean()}))
    # book on FA days by allocation size
    B = A[A["fa"]].copy()
    B["pnl"] = B["alloc"] * B["fw1"]
    B["aq"] = pd.cut(B["alloc"], [-1, 0.001, 0.5, 1.0, 3])
    out["book pnl by alloc bucket FA"] = B.groupby("aq")["pnl"].agg(["mean", "count", "sum"])
    out["fw1 by r1s quintile FA all bars"] = B.assign(q=pd.qcut(B["r1s"], 5, labels=False)).groupby("q")[["fw1", "fw3"]].mean()
    return out
