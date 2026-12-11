def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            rng = b["high"] - b["low"]
            mr = rng.rolling(20, min_periods=20).mean()
            clv = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            ratio = rng / mr
            prod = (b["close"] - b["low"]) / mr
            c = b["close"]
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": b["timestamp"].astype(str),
                "clv": clv, "ratio": ratio, "prod": prod,
                "ret1d": c.pct_change(),
                "r1": c.shift(-1) / c - 1, "r2": c.shift(-2) / c - 1,
                "r3": c.shift(-3) / c - 1, "r5": c.shift(-5) / c - 1,
                "r10": c.shift(-10) / c - 1,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
            })
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    # coin drift per horizon (non-overlapping grid, all windows)
    drift = {}
    for h in [1, 2, 3, 5, 10]:
        g = df[df["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"r{h}"].mean()
    for h in [1, 2, 3, 5, 10]:
        df[f"x{h}"] = df[f"r{h}"] - df["coin"].map(drift[h])
    fa = df[df["fa"] & df["prod"].notna() & df["r1"].notna()].copy()
    out = {}
    fa["pq"] = pd.qcut(fa["prod"].rank(method="first"), 5, labels=False)
    fa["cq"] = pd.qcut(fa["clv"].rank(method="first"), 3, labels=False)
    fa["rq"] = pd.qcut(fa["ratio"].rank(method="first"), 3, labels=False)

    def summ(g, col):
        s = g[col].dropna()
        return pd.Series({"n": len(s), "mean%": s.mean() * 100,
                          "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    out["x1 by product quintile"] = fa.groupby("pq").apply(lambda g: summ(g, "x1"))
    out["x1 by clv x ratio tercile (mean%)"] = fa.groupby(["cq", "rq"])["x1"].mean().unstack() * 100
    out["x1 by clv x ratio tercile (n)"] = fa.groupby(["cq", "rq"])["x1"].count().unstack()
    # horizons for top product quintile vs others, non-overlapping per h grid
    hr = []
    for h in [1, 2, 3, 5, 10]:
        g = fa[fa["pos"] % h == 0]
        for q in [0, 4]:
            s = g[g["pq"] == q][f"x{h}"].dropna()
            hr.append({"h": h, "q": q, "n": len(s), "mean%": s.mean() * 100,
                       "t": s.mean() / (s.std() / np.sqrt(len(s)))})
    out["horizons top/bottom quintile"] = pd.DataFrame(hr)
    top = fa[fa["pq"] == 4]
    out["top quintile x1 by coin"] = top.groupby("coin").apply(lambda g: summ(g, "x1"))
    out["top quintile x1 by year"] = top.groupby("year").apply(lambda g: summ(g, "x1"))
    # day's own return in top quintile: up day vs down day
    top = top.copy()
    top["upday"] = top["ret1d"] > 0
    out["top quintile x1 by day sign"] = top.groupby("upday").apply(lambda g: summ(g, "x1"))
    fa["retq"] = pd.qcut(fa["ret1d"].rank(method="first"), 5, labels=False)
    out["x1 by day-return quintile"] = fa.groupby("retq").apply(lambda g: summ(g, "x1"))
    out["x3 by day-return quintile (grid3)"] = fa[fa["pos"] % 3 == 0].groupby("retq").apply(lambda g: summ(g, "x3"))
    out["corr prod,x1 spearman"] = float(stats.spearmanr(fa["prod"], fa["x1"]).correlation)
    out["n fa bars, days"] = f"{len(fa)} bars, {fa['ts'].nunique()} days"
    return out
