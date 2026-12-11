def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s30 = r.rolling(30, min_periods=20).std()
            z = -r / s30
            prev = r.shift(1)
            n = len(b)
            d = pd.DataFrame({
                "coin": coin, "win": w, "year": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r": r, "prev": prev, "z": z,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            for h in [1, 2, 3, 5]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["pos"] = np.arange(n)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # coin mean daily drift (all windows) for 1d
    drift = {h: D.groupby("coin")[f"f{h}"].mean() for h in [1, 2, 3, 5]}
    for h in [1, 2, 3, 5]:
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(drift[h])
    out = {}
    fa = D[(D.trend == "falling") & (D.agit == "agitated") & (D.r < 0) & D.z.notna()].copy()
    fa["kind"] = np.where(fa.prev < 0, "after_down", "after_up")
    fa["zq"] = pd.qcut(fa.z, 5, labels=False)

    def summ(g, col):
        g = g[g[col].notna()]
        if len(g) < 5: return pd.Series({"n": len(g)})
        t = stats.ttest_1samp(g[col], 0).statistic
        sl = stats.linregress(g.z, g[col])
        return pd.Series({"n": len(g), "mean_bps": g[col].mean() * 1e4, "t": t,
                          "slope_bps": sl.slope * 1e4, "slope_t": sl.slope / sl.stderr})
    res = {}
    for k, g in fa.groupby("kind"):
        for h in [1, 2, 3, 5]:
            res[(k, h)] = summ(g, f"x{h}")
    for h in [1, 2, 3, 5]:
        res[("all_down", h)] = summ(fa, f"x{h}")
    out["by_kind_horizon"] = pd.DataFrame(res).T
    out["quintile_x1"] = fa.groupby("zq").agg(z=("z", "mean"), n=("x1", "size"), x1_bps=("x1", lambda s: s.mean() * 1e4), x3_bps=("x3", lambda s: s.mean() * 1e4))
    out["coin_x1"] = fa.groupby("coin").apply(lambda g: summ(g, "x1"))
    out["year_x1"] = fa.groupby("year").apply(lambda g: summ(g, "x1"))
    # other regimes: all down days graded
    D2 = D[(D.r < 0) & D.z.notna()].copy()
    D2["reg"] = D2.trend.astype(str) + "_" + D2.agit.astype(str)
    out["regime_x1"] = D2.groupby("reg").apply(lambda g: summ(g, "x1"))
    # up days in falling agitated: next-day (continuation/reversal)
    up = D[(D.trend == "falling") & (D.agit == "agitated") & (D.r > 0) & D.z.notna()].copy()
    up["z"] = -up["z"]
    out["fa_up_days"] = pd.DataFrame({h: summ(up, f"x{h}") for h in [1, 3]}).T
    return out
