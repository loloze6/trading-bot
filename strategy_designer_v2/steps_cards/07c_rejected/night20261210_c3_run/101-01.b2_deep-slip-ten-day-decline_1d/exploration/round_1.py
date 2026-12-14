def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [3, 5, 10, 20]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            hi = c.rolling(20, min_periods=20).max()
            vol = c.pct_change().rolling(30, min_periods=30).std()
            slip = (c - hi) / hi / vol
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "slip": slip, "rc": rc, "fc": b["forecast"].astype(float),
                              "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for h in H:
                d[f"r{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per horizon over all windows, non-overlapping grids
    drift = {}
    for h in H:
        g = df[df["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"r{h}"].mean()
    res = []
    for h in H:
        g = df[(df["pos"] % h == 0) & df["rc"] & df["slip"].notna() & df[f"r{h}"].notna()].copy()
        g["u"] = g[f"r{h}"] - g["coin"].map(drift[h])
        g["bin"] = pd.cut(g["slip"], [-100, -4, -2.5, -1.5, -0.5, -1e-9, 1e-9], labels=["<-4", "-4..-2.5", "-2.5..-1.5", "-1.5..-0.5", "-0.5..0", "at high"])
        for bn, gg in g.groupby("bin", observed=True):
            res.append({"h": h, "bin": bn, "n": len(gg), "mean_tot": gg[f"r{h}"].mean(), "mean_unusual": gg["u"].mean(),
                        "t_u": gg["u"].mean() / (gg["u"].std() / np.sqrt(len(gg))) if len(gg) > 2 else np.nan})
        sl = g[g["slip"] < 0]
        r = stats.linregress(sl["slip"], sl["u"]) if len(sl) > 5 else None
        if r: res.append({"h": h, "bin": "slope_on_slip(neg)", "n": len(sl), "mean_tot": r.slope, "mean_unusual": r.rvalue, "t_u": r.slope / r.stderr})
    out["by_depth_horizon"] = pd.DataFrame(res)
    # 10d by coin, deep vs shallow
    h = 10
    g = df[(df["pos"] % h == 0) & df["rc"] & (df["slip"] < 0) & df["r10"].notna()].copy()
    g["u"] = g["r10"] - g["coin"].map(drift[h])
    g["deep"] = g["slip"] < g["slip"].quantile(1/3)
    out["coin_10d"] = g.groupby(["coin", "deep"])["u"].agg(["count", "mean"]).unstack()
    out["year_10d"] = g.groupby(["year", "deep"])["u"].agg(["count", "mean"]).unstack()
    # other regimes, deep slip 10d unusual
    g2 = df[(df["pos"] % h == 0) & (df["slip"] < 0) & df["r10"].notna()].copy()
    g2["u"] = g2["r10"] - g2["coin"].map(drift[h])
    g2["deep"] = g2["slip"] < -2.5
    out["regimes_10d"] = g2.groupby(["trend", "agit", "deep"])["u"].agg(["count", "mean"]).unstack()
    # forecast relation in rising calm
    g3 = df[(df["pos"] % h == 0) & df["rc"] & (df["fc"] < 0) & df["r10"].notna()].copy()
    g3["u"] = g3["r10"] - g3["coin"].map(drift[h])
    g3["q"] = pd.qcut(g3["fc"].abs(), 3, labels=["small", "mid", "large"], duplicates="drop")
    out["fc_terciles_10d"] = g3.groupby("q", observed=True)["u"].agg(["count", "mean", "std"])
    out["rc_share_days"] = float(df["rc"].mean())
    return out
