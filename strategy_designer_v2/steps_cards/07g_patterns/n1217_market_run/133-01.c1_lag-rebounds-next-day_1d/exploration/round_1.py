def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c).diff()
            mr = b["market_return"].astype(float)
            gap = lr - mr
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "gap": gap, "mr": mr, "lr": lr,
                "n1": c.shift(-1) / c - 1,
                "n3": c.shift(-3) / c - 1,
                "n5": c.shift(-5) / c - 1,
                "pos": np.arange(len(b)),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "vol20": lr.rolling(20).std(),
                "absgap5": gap.abs().rolling(5).sum(),
                "relvol": b["volume"].astype(float) / b["volume"].astype(float).rolling(20).median(),
            })
            d["pg"] = d["gap"] / d["gap"].rolling(60, min_periods=20).std()
            d["gap3"] = gap.rolling(3).sum()
            d["gap10"] = gap.rolling(10).sum()
            d["bookg"] = d["alloc"] * d["n1"]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D.groupby("coin")["n1"].mean()
    D["x1"] = D["n1"] - D["coin"].map(drift)
    D = D.dropna(subset=["gap", "n1", "pg"])
    out = {}
    def summ(g, col="x1"):
        s = g[col]
        return pd.Series({"n": len(s), "mean%": 100*s.mean(), "t": s.mean()/(s.std()/np.sqrt(len(s))) if len(s) > 2 else np.nan})
    D["q"] = pd.qcut(D["pg"], 10, labels=False)
    out["next1 excess by std-gap decile"] = D.groupby("q").apply(summ)
    D["mq"] = pd.qcut(D["mr"], 10, labels=False)
    out["next1 excess by market move decile"] = D.groupby("mq").apply(summ)
    D["reg"] = D["trend"].astype(str) + "_" + D["agit"].astype(str)
    # slope t of x1 on -pg by regime
    def slope(g):
        if len(g) < 50: return pd.Series({"n": len(g)})
        r = stats.linregress(g["pg"], g["x1"])
        return pd.Series({"n": len(g), "slope_bp": r.slope*1e4, "t": r.slope/r.stderr,
                          "lag_mean%": 100*g.loc[g.pg < -1, "x1"].mean(), "lead_mean%": 100*g.loc[g.pg > 1, "x1"].mean()})
    out["slope next1 on std gap by regime"] = D.groupby("reg").apply(slope)
    out["slope by year"] = D.groupby("year").apply(slope)
    out["slope by weekday"] = D.groupby("wd").apply(slope)
    D["vq"] = D.groupby("coin")["vol20"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["slope by own vol tercile"] = D.groupby("vq").apply(slope)
    D["rvq"] = pd.qcut(D["relvol"], 4, labels=False, duplicates="drop")
    out["slope by relvol quartile"] = D.groupby("rvq").apply(slope)
    D["amq"] = pd.qcut(D["mr"].abs(), 3, labels=False)
    out["slope by |market move| tercile"] = D.groupby("amq").apply(slope)
    # multi-day gaps, non-overlapping 3-day grid
    E = D.dropna(subset=["gap3", "n3"])
    E = E[E["pos"] % 3 == 0].copy()
    d3 = D.groupby("coin")["n3"].mean()
    E["x3"] = E["n3"] - E["coin"].map(d3)
    E["g3q"] = pd.qcut(E["gap3"], 5, labels=False)
    out["next3 excess by 3d gap quintile"] = E.groupby("g3q").apply(lambda g: summ(g, "x3"))
    F = D.dropna(subset=["gap10", "n5"])
    F = F[F["pos"] % 5 == 0].copy()
    d5 = D.groupby("coin")["n5"].mean()
    F["x5"] = F["n5"] - F["coin"].map(d5)
    F["g10q"] = pd.qcut(F["gap10"], 5, labels=False)
    out["next5 excess by 10d gap quintile"] = F.groupby("g10q").apply(lambda g: summ(g, "x5"))
    out["book gain by regime (bp per coin-day)"] = D.groupby("reg").agg(n=("bookg", "size"), mean_bp=("bookg", lambda s: 1e4*s.mean()), inpos=("alloc", lambda s: (s.abs() > 0).mean()))
    out["slope by coin"] = D.groupby("coin").apply(slope)
    return out
