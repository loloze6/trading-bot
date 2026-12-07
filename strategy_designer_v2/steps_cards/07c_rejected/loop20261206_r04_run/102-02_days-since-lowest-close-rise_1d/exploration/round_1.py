def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [1, 3, 5, 10, 20]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            s = pd.Series(c)
            low30 = s.rolling(30, min_periods=30).min()
            idx = np.arange(n)
            k = np.full(n, np.nan)
            for t in range(29, n):
                seg = c[t-29:t+1]
                j = 29 - np.where(seg == seg.min())[0][-1]
                k[t] = j
            dist = s / low30 - 1
            r10 = s / s.shift(10) - 1
            r30 = s / s.shift(30) - 1
            hi30 = s.rolling(30, min_periods=30).max()
            pos = (s - low30) / (hi30 - low30)
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            d = pd.DataFrame({"coin": coin, "win": w, "i": idx, "k": k, "dist": dist.values,
                              "r10": r10.values, "r30": r30.values, "pos": pos.values, "fa": fa})
            for h in H:
                d[f"f{h}"] = s.shift(-h).values / c - 1
                d[f"g{h}"] = (idx % h == 0)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # coin mean h-return on grid over all windows
    for h in H:
        m = D[D[f"g{h}"]].groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(m)
    F = D[D.fa & D.k.notna()]
    # slope on k by horizon
    res = []
    for h in H:
        g = F[F[f"g{h}"]].dropna(subset=[f"x{h}"])
        sl = stats.linregress(g["k"], g[f"x{h}"])
        sd = stats.linregress(g["dist"], g[f"x{h}"])
        # both
        X = np.column_stack([np.ones(len(g)), g["k"], g["dist"]])
        beta, *_ = np.linalg.lstsq(X, g[f"x{h}"].values, rcond=None)
        resid = g[f"x{h}"].values - X @ beta
        s2 = resid @ resid / (len(g) - 3)
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        res.append({"h": h, "n": len(g), "slope_k": sl.slope, "t_k": sl.slope / sl.stderr,
                    "slope_dist": sd.slope, "t_dist": sd.slope / sd.stderr,
                    "t_k_joint": beta[1] / se[1], "t_dist_joint": beta[2] / se[2],
                    "mean_x": g[f"x{h}"].mean(), "mean_raw": g[f"f{h}"].mean()})
    out["slopes_by_horizon_FA"] = pd.DataFrame(res)
    # buckets of k, 5d and 10d
    F2 = F.copy()
    F2["kb"] = pd.cut(F2["k"], [-1, 0, 2, 5, 10, 20, 29])
    for h in [5, 10]:
        g = F2[F2[f"g{h}"]].dropna(subset=[f"x{h}"])
        out[f"k_bucket_x{h}"] = g.groupby("kb", observed=True)[f"x{h}"].agg(["count", "mean", "median", lambda v: (v > 0).mean()])
    for h in [5, 10]:
        g = F2[F2[f"g{h}"]].dropna(subset=[f"x{h}"])
        g = g.assign(db=pd.qcut(g["dist"], 5, duplicates="drop"))
        out[f"dist_quintile_x{h}"] = g.groupby("db", observed=True)[f"x{h}"].agg(["count", "mean", "median"])
        g = g.assign(rb=pd.qcut(g["r30"], 5, duplicates="drop"))
        out[f"r30_quintile_x{h}"] = g.groupby("rb", observed=True)[f"x{h}"].agg(["count", "mean", "median"])
        g = g.assign(pb=pd.qcut(g["pos"], 5, duplicates="drop"))
        out[f"pos30_quintile_x{h}"] = g.groupby("pb", observed=True)[f"x{h}"].agg(["count", "mean", "median"])
    # per coin slope k on 5d
    pc = []
    for coin, g in F[F["g5"]].dropna(subset=["x5"]).groupby("coin"):
        if len(g) > 10:
            sl = stats.linregress(g["k"], g["x5"])
            pc.append({"coin": coin, "n": len(g), "slope": sl.slope, "t": sl.slope / sl.stderr, "mean_x5": g["x5"].mean()})
    out["per_coin_k_5d"] = pd.DataFrame(pc)
    # per window slope k on 10d
    pw = []
    for w, g in F[F["g5"]].dropna(subset=["x5"]).groupby("win"):
        if len(g) > 8:
            sl = stats.linregress(g["k"], g["x5"])
            pw.append({"win": w, "n": len(g), "slope": sl.slope, "t": sl.slope / sl.stderr, "mean_x5": g["x5"].mean()})
    out["per_window_k_5d"] = pd.DataFrame(pw)
    out["share_FA_bars"] = float(D.fa.mean())
    return out
