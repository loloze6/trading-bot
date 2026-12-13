def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            lo = b["low"].astype(float)
            n = len(b)
            dsl = c.rolling(30, min_periods=30).apply(lambda x: 29 - np.argmin(x), raw=True)
            dsl10 = c.rolling(10, min_periods=10).apply(lambda x: 9 - np.argmin(x), raw=True)
            low30 = c.rolling(30, min_periods=30).min()
            high30 = c.rolling(30, min_periods=30).max()
            low10 = c.rolling(10, min_periods=10).min()
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            # age of falling-agitated run
            age = fa.astype(int).groupby((~fa).cumsum()).cumsum()
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(n),
                "ts": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "fa": fa, "dsl": dsl, "dsl10": dsl10, "age": age,
                "bounce": c / low30 - 1, "bounce10": c / low10 - 1,
                "depth": c / high30 - 1,
                "past1": c / c.shift(1) - 1, "past10": c / c.shift(10) - 1,
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            for h in [1, 3, 5]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in [1, 3, 5]:
        g = D[D["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(drift)
    F = D[D["fa"] & D["dsl"].notna()].copy()
    def slope_t(g, v, y):
        g = g.dropna(subset=[v, y])
        sl = stats.linregress(g[v], g[y]); return sl.slope / sl.stderr, len(g)
    res = {}
    for h in [1, 3, 5]:
        g = F[F["pos"] % h == 0]
        for v in ["dsl", "dsl10", "bounce", "bounce10", "depth", "past1", "past10", "age"]:
            t, n = slope_t(g, v, f"x{h}")
            res[(h, v)] = {"slope_t": t, "n": n}
    out["slope_t_by_h_var"] = pd.DataFrame(res).T
    # day-clustered mean of x1 in regime, and by year / coin
    g1 = F.dropna(subset=["x1"])
    day = g1.groupby("ts")["x1"].sum()
    out["x1_mean_dayclustered_t"] = float(g1["x1"].mean() / (day.std(ddof=1) * np.sqrt(len(day)) / len(g1)))
    out["x1_n_days"] = int(len(day))
    out["x1_by_year"] = g1.groupby("year")["x1"].agg(["count", "mean"])
    out["x1_by_coin"] = g1.groupby("coin")["x1"].agg(["count", "mean"])
    # bounce quintiles at h=1 and h=3
    for h in [1, 3]:
        g = F[F["pos"] % h == 0].dropna(subset=[f"x{h}"])
        out[f"x{h}_by_bounce_q"] = g.groupby(pd.qcut(g["bounce"], 5, labels=False))[f"x{h}"].agg(["count", "mean"])
        out[f"x{h}_by_bounce10_q"] = g.groupby(pd.qcut(g["bounce10"], 5, labels=False))[f"x{h}"].agg(["count", "mean"])
        out[f"x{h}_by_age_q"] = g.groupby(pd.qcut(g["age"], 4, labels=False, duplicates="drop"))[f"x{h}"].agg(["count", "mean"])
    # 2x2 fresh vs near low
    g = F[F["pos"] % 1 == 0].dropna(subset=["x1"])
    g["fresh"] = g["dsl"] <= 5
    g["near"] = g["bounce"] <= g["bounce"].median()
    out["x1_fresh_near_2x2"] = g.groupby(["fresh", "near"])["x1"].agg(["count", "mean"])
    out["share_long_alloc_in_regime"] = float((F["alloc"] > 0).mean())
    return out
