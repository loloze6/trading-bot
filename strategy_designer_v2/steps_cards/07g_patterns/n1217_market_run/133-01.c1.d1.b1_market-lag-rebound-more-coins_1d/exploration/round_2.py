def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c / c.shift(1))
            mr = b["market_return"].astype(float)
            gap = lr - mr
            gsc = gap.abs().shift(1).rolling(60, min_periods=20).mean()
            msc = mr.abs().shift(1).rolling(60, min_periods=20).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "lr": lr, "mr": mr, "gap": gap, "zg": gap / gsc, "zm": mr / msc,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            for h in (1, 2, 3):
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 3):
        D[f"x{h}"] = D[f"f{h}"] - D[f"f{h}"].mean()
    D["day"] = D["ts"].dt.floor("D")
    D["year"] = D["ts"].dt.year
    out = {}

    def dayreg(s, ycol, xcols):
        # day-level: mean over coins of y and x per day, OLS with n = days
        s = s.dropna(subset=[ycol] + xcols)
        g = s.groupby("day")[[ycol] + xcols].mean()
        if len(g) < 30: return [np.nan] * (2 * len(xcols)) + [len(g)]
        X = np.column_stack([np.ones(len(g))] + [g[x].values for x in xcols])
        y = g[ycol].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        r = y - X @ beta
        # White robust SE
        XtXi = np.linalg.inv(X.T @ X)
        V = XtXi @ (X.T * r ** 2) @ X @ XtXi
        res = []
        for i in range(1, len(xcols) + 1):
            res += [beta[i], beta[i] / np.sqrt(V[i, i])]
        return res + [len(g)]

    # 1) day-level: next day on standardised gap and standardised market move
    res = []
    for name, s in [("all", D)] + [(t, D[D["trend"] == t]) for t in ("rising", "choppy", "falling")]:
        res.append([name] + dayreg(s, "x1", ["zg", "zm"]))
    out["day-level x1 ~ zg + zm (robust t, n=days)"] = pd.DataFrame(
        res, columns=["set", "b_zg", "t_zg", "b_zm", "t_zm", "days"])
    # 2) market move alone, signed parts (down days vs up days), by trend
    D["zm_dn"] = D["zm"].clip(upper=0)
    D["zm_up"] = D["zm"].clip(lower=0)
    res = []
    for name, s in [("all", D)] + [(t, D[D["trend"] == t]) for t in ("rising", "choppy", "falling")] + \
                   [(a, D[D["agit"] == a]) for a in ("calm", "agitated")]:
        res.append([name] + dayreg(s, "x1", ["zm_dn", "zm_up"]))
    out["day-level x1 ~ market down part + up part"] = pd.DataFrame(
        res, columns=["set", "b_dn", "t_dn", "b_up", "t_up", "days"])
    # 3) stability by year: market-down slope, all regimes
    res = []
    for y, s in D.groupby("year"):
        res.append([y] + dayreg(s, "x1", ["zm_dn"]))
    out["by year: x1 ~ market down part"] = pd.DataFrame(res, columns=["year", "b_dn", "t_dn", "days"])
    # 4) graded buckets of market move (standardised), day-level mean x1, t of day means
    g = D.dropna(subset=["zm", "x1"]).groupby("day").agg(x1=("x1", "mean"), zm=("zm", "first"))
    g["b"] = pd.cut(g["zm"], [-np.inf, -20, -15, -10, -5, 0, 5, 10, 15, 20, np.inf])
    out["day-level x1% by market move (usual=10)"] = g.groupby("b", observed=True)["x1"].agg(
        mean=lambda v: v.mean() * 100, t=lambda v: v.mean() / (v.std() / np.sqrt(len(v))), days="count")
    # 5) horizons 2, 3 on grid, market-down slope
    res = []
    for h in (2, 3):
        G = D[D["pos"] % h == 0]
        res.append([h] + dayreg(G, f"x{h}", ["zm_dn", "zm_up"]))
    out["grid h2/h3 ~ market down + up"] = pd.DataFrame(res, columns=["h", "b_dn", "t_dn", "b_up", "t_up", "days"])
    # 6) by window, all regimes: down slope sign count
    res = []
    for w, s in D.groupby("win"):
        r = dayreg(s, "x1", ["zm_dn"])
        res.append([w] + r)
    W = pd.DataFrame(res, columns=["win", "b_dn", "t_dn", "days"])
    out["by window: market-down slope"] = W
    out["windows with negative down slope (rebound)"] = f"{(W['b_dn'] < 0).sum()} of {W['b_dn'].notna().sum()}"
    return out
