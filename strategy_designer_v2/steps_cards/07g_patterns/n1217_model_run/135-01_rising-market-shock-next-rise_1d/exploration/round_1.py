def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s = r.rolling(20, min_periods=15).std().shift(1)
            z = r / s
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "pos": np.arange(len(b)),
                "r": r, "z": z,
                "trend": b["regime_trend"].values,
                "agit": b["regime_agitation"].values,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday.values,
                "alloc": b["postRebalance_current_allocation"].astype(float).values,
            })
            for h in (1, 2, 3, 5):
                d[f"f{h}"] = c.shift(-h) / c - 1
            # return over the past 20 days
            d["r20"] = c / c.shift(20) - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows
    drift = {h: D.groupby("coin")[f"f{h}"].mean() for h in (1, 2, 3, 5)}
    for h in (1, 2, 3, 5):
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(drift[h])
    D = D.dropna(subset=["z", "x1"])
    D["az"] = D["z"].abs()
    D["zb"] = pd.cut(D["z"], [-np.inf, -2, -1, -0.5, 0.5, 1, 2, np.inf])

    def summ(g, col="x1"):
        v = g[col].dropna()
        n = len(v)
        m = v.mean()
        t = m / (v.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"n": n, "mean_bps": m * 1e4, "t": t})

    out = {}
    out["by trend x signed shock bucket (next day excess, bps)"] = (
        D.groupby(["trend", "zb"], observed=True).apply(summ).round(2))
    out["by trend x agitation, |z|>1.5 vs rest"] = (
        D.assign(big=D["az"] > 1.5)
         .groupby(["trend", "agit", "big"]).apply(summ).round(2))
    # slope of x1 on |z| per trend x agitation
    sl = []
    for (t, a), g in D.groupby(["trend", "agit"]):
        g = g.dropna(subset=["x1", "az"])
        if len(g) > 50:
            res = stats.linregress(g["az"], g["x1"])
            sl.append({"trend": t, "agit": a, "n": len(g),
                       "slope_bps": res.slope * 1e4, "t": res.slope / res.stderr})
    out["slope x1 on |z|"] = pd.DataFrame(sl).round(2)
    # multi-horizon after big shocks, non-overlapping grid
    mh = []
    for h in (2, 3, 5):
        g = D[(D["pos"] % h == 0)]
        for t in ["rising", "falling", "choppy"]:
            for side, m in [("up", g["z"] > 1.5), ("down", g["z"] < -1.5), ("ord", g["az"] <= 1.5)]:
                v = g[(g["trend"] == t) & m][f"x{h}"].dropna()
                if len(v) > 5:
                    mh.append({"h": h, "trend": t, "shock": side, "n": len(v),
                               "mean_bps": v.mean() * 1e4,
                               "t": v.mean() / (v.std(ddof=1) / np.sqrt(len(v)))})
    out["multi-horizon by trend and shock"] = pd.DataFrame(mh).round(2)
    out["weekday x trend"] = D.groupby(["trend", "wd"]).apply(summ).round(2)
    # past 20-day return in rising regime
    R = D[D["trend"] == "rising"].copy()
    R["r20q"] = pd.qcut(R["r20"], 5)
    out["rising: by past 20d return quintile"] = R.groupby("r20q", observed=True).apply(summ).round(2)
    out["falling: by past 20d return quintile"] = (
        D[D["trend"] == "falling"].assign(q=lambda x: pd.qcut(x["r20"], 5))
        .groupby("q", observed=True).apply(summ).round(2))
    return out
