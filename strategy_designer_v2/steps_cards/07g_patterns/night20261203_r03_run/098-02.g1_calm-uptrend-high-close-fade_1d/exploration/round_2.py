def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; v = b["volume"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=10).std()
            rng = (h - l) / c
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "cloc": (c - l) / (h - l).replace(0, np.nan),
                "r1z": r1 / sd20,
                "rngz": rng / rng.rolling(20, min_periods=10).mean(),
                "volz": v / v.rolling(20, min_periods=10).mean(),
                "f1": c.shift(-1) / c - 1,
                "f2": c.shift(-2) / c - 1,
                "f3": c.shift(-3) / c - 1,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "bret": b["postRebalance_total_value"].pct_change().shift(-1),
            })
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    def tt(x):
        x = x.dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    # horizons for cloc slope, each on its own grid
    hz = {}
    for H in [1, 2, 3]:
        col = f"f{H}"
        g = d[d["pos"] % H == 0].copy()
        g["ex"] = g[col] - g["coin"].map(g.groupby("coin")[col].mean())
        g = g[g["rc"]][["cloc", "ex", "r1z", "rngz", "volz", "coin", "win", "yr"]].dropna()
        sl = stats.linregress(g["cloc"], g["ex"])
        hz[H] = {"n": len(g), "t": sl.slope / sl.stderr, "slope%": 100 * sl.slope}
        if H == 2:
            G = g
    out["cloc_by_horizon"] = pd.DataFrame(hz).T
    G = G.copy()
    G["cq"] = pd.qcut(G["cloc"], 5, labels=False)
    out["h2_by_cloc_quintile"] = G.groupby("cq")["ex"].apply(tt).unstack()
    # by coin and by year: slope t
    def slt(x):
        if len(x) < 15: return pd.Series({"n": len(x), "t": np.nan})
        s = stats.linregress(x["cloc"], x["ex"]); return pd.Series({"n": len(x), "t": s.slope / s.stderr})
    out["cloc_t_by_coin"] = G.groupby("coin").apply(slt)
    out["cloc_t_by_year"] = G.groupby("yr").apply(slt)
    # high close split by quiet vs loud day (range and volume), and by up/down day
    hi = G[G["cloc"] >= G["cloc"].quantile(2 / 3)]
    out["hi_by_volz_half"] = hi.groupby(hi["volz"] > hi["volz"].median())["ex"].apply(tt).unstack()
    out["hi_by_rngz_half"] = hi.groupby(hi["rngz"] > hi["rngz"].median())["ex"].apply(tt).unstack()
    out["hi_by_r1z_sign"] = hi.groupby(hi["r1z"] > 0)["ex"].apply(tt).unstack()
    # interaction cloc * low volume: product term
    G["quiet_hi"] = G["cloc"] * (1 / G["volz"].clip(lower=0.2))
    s = stats.linregress(G["quiet_hi"], G["ex"]); out["cloc_over_volz_t"] = s.slope / s.stderr
    # multiple regression cloc + volz + r1z
    X = np.column_stack([np.ones(len(G)), G["cloc"], G["volz"], G["r1z"]])
    beta, *_ = np.linalg.lstsq(X, G["ex"].values, rcond=None)
    resid = G["ex"].values - X @ beta
    s2 = resid @ resid / (len(G) - 4); cov = s2 * np.linalg.inv(X.T @ X)
    out["multi_t(cloc,volz,r1z)"] = pd.Series(beta[1:] / np.sqrt(np.diag(cov))[1:], index=["cloc", "volz", "r1z"])
    return out
