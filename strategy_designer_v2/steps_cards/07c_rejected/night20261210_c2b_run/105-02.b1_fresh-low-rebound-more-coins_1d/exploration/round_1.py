def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(b)
            lowpos = c.rolling(30, min_periods=30).apply(lambda x: 29 - np.argmin(x), raw=True)
            low30 = c.rolling(30, min_periods=30).min()
            high30 = c.rolling(30, min_periods=30).max()
            r5past = c / c.shift(5) - 1
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(n),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "dsl": lowpos, "bounce": c / low30 - 1, "depth": c / high30 - 1,
                "past5": r5past,
            })
            for h in [1, 2, 3, 5, 10, 20]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # coin drift per horizon on own grid
    for h in [1, 2, 3, 5, 10, 20]:
        g = D[D["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(drift)
    F = D[D["fa"] & D["dsl"].notna()].copy()
    F["dbin"] = pd.cut(F["dsl"], [-1, 0, 2, 5, 10, 20, 29], labels=["0", "1-2", "3-5", "6-10", "11-20", "21-29"])
    res = {}
    for h in [1, 2, 3, 5, 10, 20]:
        g = F[F["pos"] % h == 0].dropna(subset=[f"x{h}"])
        sl = stats.linregress(-g["dsl"], g[f"x{h}"])
        res[h] = {"n": len(g), "slope_fresh_t": sl.slope / sl.stderr, "mean_x": g[f"x{h}"].mean(),
                  "mean_x_t": stats.ttest_1samp(g[f"x{h}"], 0).statistic, "mean_total": g[f"f{h}"].mean()}
    out["by_horizon_recency_slope"] = pd.DataFrame(res).T
    g5 = F[F["pos"] % 5 == 0].dropna(subset=["x5"])
    out["x5_by_daysince"] = g5.groupby("dbin")["x5"].agg(["count", "mean", "median", lambda s: (s > 0).mean()])
    g10 = F[F["pos"] % 10 == 0].dropna(subset=["x10"])
    out["x10_by_daysince"] = g10.groupby("dbin")["x10"].agg(["count", "mean", "median"])
    g1 = F.dropna(subset=["x1"])
    out["x1_by_daysince_allbars"] = g1.groupby("dbin")["x1"].agg(["count", "mean"])
    out["x5_by_coin"] = g5.groupby("coin").apply(lambda s: pd.Series({"n": len(s), "mean": s["x5"].mean(),
        "corr_fresh": np.corrcoef(-s["dsl"], s["x5"])[0, 1] if len(s) > 3 else np.nan}))
    out["x5_by_year"] = g5.groupby("year").apply(lambda s: pd.Series({"n": len(s), "mean": s["x5"].mean(),
        "corr_fresh": np.corrcoef(-s["dsl"], s["x5"])[0, 1] if len(s) > 3 else np.nan}))
    for v in ["bounce", "depth", "past5"]:
        q = pd.qcut(g5[v], 4, labels=False, duplicates="drop")
        out[f"x5_by_{v}_quartile"] = g5.groupby(q)["x5"].agg(["count", "mean"])
        sl = stats.linregress(g5[v], g5["x5"])
        out[f"slope_t_x5_on_{v}"] = float(sl.slope / sl.stderr)
    # fresh low with small bounce vs large bounce
    fr = g5[g5["dsl"] <= 2]
    out["fresh_by_bounce_half"] = fr.groupby(fr["bounce"] > fr["bounce"].median())["x5"].agg(["count", "mean"])
    out["fresh_by_depth_half"] = fr.groupby(fr["depth"] < fr["depth"].median())["x5"].agg(["count", "mean"])
    return out
