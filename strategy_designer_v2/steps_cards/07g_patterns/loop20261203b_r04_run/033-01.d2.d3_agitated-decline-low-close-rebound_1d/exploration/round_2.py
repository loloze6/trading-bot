def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            d["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            d["clv"] = (c - l) / (h - l).replace(0, np.nan)
            d["r1"] = c.pct_change()
            d["vol60"] = d["r1"].rolling(60, min_periods=20).std()
            d["z1"] = d["r1"] / d["vol60"].shift(1)
            d["f1"] = c.shift(-1) / c - 1
            d["f2"] = c.shift(-2) / c - 1
            d["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            d["fc"] = b["forecast"]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    dr1 = D.groupby("coin")["f1"].mean()
    D["x1"] = D["f1"] - D["coin"].map(dr1)
    g2 = D[D["pos"] % 2 == 0]
    dr2 = g2.groupby("coin")["f2"].mean()
    D["x2"] = D["f2"] - D["coin"].map(dr2)
    F = D[D["fa"]].dropna(subset=["x1", "clv", "z1"]).copy()
    out = {}
    def ct(s, days):
        # t of mean, deviations summed per day
        dev = (s - s.mean()).groupby(days).sum()
        n = len(dev)
        se = np.sqrt((dev ** 2).sum() * n / (n - 1)) / len(s)
        return s.mean() / se, n
    # day-clustered spearman-like: slope of x1 on feature, clustered
    def cl_slope(df, feat, y="x1"):
        df = df.dropna(subset=[feat, y])
        xz = (df[feat] - df[feat].mean()) / df[feat].std()
        yy = df[y] - df[y].mean()
        b = (xz * yy).sum() / (xz ** 2).sum()
        e = yy - b * xz
        sc = (xz * e).groupby(df["day"]).sum()
        n = len(sc)
        se = np.sqrt((sc ** 2).sum() * n / (n - 1)) / (xz ** 2).sum()
        return pd.Series({"slope_per_sd": b, "t_cl": b / se, "days": n, "n": len(df)})
    out["slopes h1 (clustered)"] = pd.DataFrame({f: cl_slope(F, f) for f in ["clv", "r1", "z1"]}).T
    out["slopes h2 (clustered, grid 2)"] = pd.DataFrame({f: cl_slope(F[F["pos"] % 2 == 0], f, "x2") for f in ["clv", "r1", "z1"]}).T
    # joint: r1 within clv halves, clv within r1 sign
    F["clvq"] = pd.qcut(F["clv"], 3, labels=["low", "mid", "high"])
    F["r1q"] = pd.qcut(F["z1"], 3, labels=["down", "flat", "up"])
    j = F.groupby(["r1q", "clvq"])["x1"].agg(["size", "mean"])
    out["x1 by z1 tercile x clv tercile"] = j
    # multivariate clustered
    df = F.copy()
    X = np.column_stack([np.ones(len(df)), (df["clv"]-df["clv"].mean())/df["clv"].std(), (df["z1"]-df["z1"].mean())/df["z1"].std()])
    y = df["x1"].values
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ beta
    S = pd.DataFrame(X * e[:, None]).groupby(df["day"].values).sum().values
    XtXi = np.linalg.inv(X.T @ X)
    V = XtXi @ (S.T @ S) @ XtXi
    out["joint reg clv & z1"] = pd.DataFrame({"beta": beta, "t": beta / np.sqrt(np.diag(V))}, index=["const", "clv", "z1"])
    # graded down-day: bottom tercile z1, by z1 quintile within negatives
    neg = F[F["z1"] < 0].copy()
    neg["q"] = pd.qcut(neg["z1"].rank(method="first"), 4, labels=False)
    out["negative z1 quartiles"] = neg.groupby("q").agg(z=("z1", "mean"), n=("x1", "size"), mx=("x1", "mean"))
    out["neg z1 slope (clustered)"] = cl_slope(neg, "z1")
    # by window stability of z1 slope sign, and clv
    res = {}
    for w, gw in F.groupby("win"):
        if len(gw) >= 20:
            res[w] = pd.Series({"n": len(gw), "rho_z1": stats.spearmanr(gw["z1"], gw["x1"])[0],
                                "rho_clv": stats.spearmanr(gw["clv"], gw["x1"])[0]})
    out["per window rho"] = pd.DataFrame(res).T
    # weekday clustered
    wdr = {}
    for wd, gw in F.groupby("wd"):
        t, n = ct(gw["x1"], gw["day"])
        wdr[wd] = pd.Series({"n": len(gw), "mean": gw["x1"].mean(), "t_cl": t, "days": n})
    out["weekday clustered"] = pd.DataFrame(wdr).T
    # book: mean book return on days after big down vs others in fa
    out["fa by coin"] = F.groupby("coin").agg(n=("x1", "size"), rho_z1=("z1", lambda s: stats.spearmanr(s, F.loc[s.index, "x1"])[0]))
    return out
