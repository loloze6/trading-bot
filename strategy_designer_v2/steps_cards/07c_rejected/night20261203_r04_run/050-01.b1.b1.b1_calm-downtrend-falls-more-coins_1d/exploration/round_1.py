def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            s7 = (c / c.shift(7) - 1) / (sd30 * np.sqrt(7))
            r20 = c / c.shift(20) - 1
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "s7": s7, "r20": r20,
                               "fc": b["forecast"].astype(float),
                               "fall_calm": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm"),
                               "ts": b["timestamp"]})
            for h in [1, 3, 5, 10, 20]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.DataFrame(pd.concat(rows, ignore_index=True))
    out = {}
    # drift per coin per horizon, non-overlapping grid on all windows
    drift = {}
    for h in [1, 3, 5, 10, 20]:
        g = A[(A["pos"] % h == 0)].dropna(subset=[f"f{h}"])
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in [1, 3, 5, 10, 20]:
        A[f"u{h}"] = A[f"f{h}"] - A["coin"].map(drift[h])
    F = A[A["fall_calm"]].dropna(subset=["s7"])
    F = F.copy()
    F["bucket"] = pd.cut(F["s7"], [-99, -2, -1, -0.5, 0, 0.5, 1, 2, 99])
    # by bucket, multiple horizons, grid on h
    res = []
    for h in [1, 3, 5, 10, 20]:
        g = F[F["pos"] % h == 0].dropna(subset=[f"u{h}"])
        for bk, gg in g.groupby("bucket", observed=True):
            x = gg[f"u{h}"]
            res.append({"h": h, "bucket": str(bk), "n": len(x), "mean_unusual": x.mean(),
                        "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out["falling calm: unusual fwd move (long sign) by scaled 7d bucket"] = pd.DataFrame(res)
    # correlation s7 vs forward unusual, per horizon
    cr = []
    for h in [1, 3, 5, 10, 20]:
        g = F[F["pos"] % h == 0].dropna(subset=[f"u{h}"])
        cr.append({"h": h, "n": len(g), "spearman": g["s7"].corr(g[f"u{h}"], method="spearman"),
                   "pearson": g["s7"].corr(g[f"u{h}"])})
    out["corr scaled7 vs fwd unusual"] = pd.DataFrame(cr)
    # large falls by coin and by window, h=5
    g = F[(F["pos"] % 5 == 0) & (F["s7"] <= -1)].dropna(subset=["u5"])
    out["s7<=-1, h5 short-signed unusual by coin"] = g.groupby("coin")["u5"].agg(lambda x: -x.mean()).to_frame("mean").join(g.groupby("coin").size().rename("n"))
    out["s7<=-1, h5 short-signed by window"] = g.groupby("win")["u5"].agg(lambda x: -x.mean()).to_frame("mean").join(g.groupby("win").size().rename("n"))
    # all days in falling calm: what does the coin do
    g5 = F[F["pos"] % 5 == 0].dropna(subset=["f5"])
    out["falling calm overall h5 raw and unusual"] = pd.Series({"n": len(g5), "raw_mean": g5["f5"].mean(),
        "unusual_mean": g5["u5"].mean(), "t_unusual": g5["u5"].mean()/(g5["u5"].std()/np.sqrt(len(g5)))})
    # large falls split by 20d return depth
    g = F[(F["pos"] % 5 == 0) & (F["s7"] <= -1)].dropna(subset=["u5", "r20"]).copy()
    g["r20q"] = pd.qcut(g["r20"], 3, labels=["deep", "mid", "shallow"])
    out["s7<=-1, h5 unusual (long sign) by 20d return tercile"] = g.groupby("r20q", observed=True)["u5"].agg(["count", "mean"])
    return out
