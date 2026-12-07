def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []; drift = {}
    for coin, wins in bars.items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(c)
            for i in range(0, n - 5, 5):
                allr.append(c[i + 5] / c[i] - 1)
            hi3 = b["high"].rolling(3).max(); lo3 = b["low"].rolling(3).min()
            mid = (hi3 + lo3) / 2
            loc = (b["close"] - lo3) / (hi3 - lo3)
            sd20 = b["close"].pct_change().rolling(20).std()
            stretch = (hi3 - lo3) / b["close"] / sd20
            push = (b["close"] - mid) / b["close"] / sd20
            r3 = b["close"].pct_change(3) / sd20
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n - 5, 5):
                if not ra.iloc[i] or pd.isna(stretch.iloc[i]):
                    continue
                rows.append({"coin": coin, "win": w, "year": ts.iloc[i].year, "day": ts.iloc[i].normalize(),
                             "loc": loc.iloc[i], "stretch": stretch.iloc[i], "push": push.iloc[i],
                             "r3": r3.iloc[i], "r5": c[i + 5] / c[i] - 1})
        drift[coin] = np.mean(allr)
    df = pd.DataFrame(rows)
    df["x5"] = df.r5 - df.coin.map(drift)
    out = {}
    def reg(g, x):
        g = g.dropna(subset=[x, "x5"])
        lr = stats.linregress(g[x], g.x5)
        return {"slope": lr.slope, "t": lr.slope / lr.stderr, "n": len(g), "mean": g.x5.mean()}
    res = {}
    for x in ("push", "loc", "stretch", "r3"):
        res[("all", x)] = reg(df, x)
    up = df[df["loc"] >= 0.5]
    res[("upper half", "stretch")] = reg(up, "stretch")
    res[("upper half", "push")] = reg(up, "push")
    lo = df[df["loc"] < 0.5]
    res[("lower half", "stretch")] = reg(lo, "stretch")
    # multivariate push + stretch
    g = df.dropna(subset=["push", "stretch", "x5"])
    X = np.column_stack([np.ones(len(g)), g.push, g.stretch])
    beta, *_ = np.linalg.lstsq(X, g.x5, rcond=None)
    resid = g.x5 - X @ beta
    s2 = resid.var(ddof=3); cov = s2 * np.linalg.inv(X.T @ X)
    out["multi push+stretch t"] = pd.Series({"t_push": beta[1] / np.sqrt(cov[1, 1]), "t_stretch": beta[2] / np.sqrt(cov[2, 2])})
    out["regressions"] = pd.DataFrame(res).T
    df["pq"] = pd.qcut(df.push, 5, labels=False)
    out["by push quintile"] = df.groupby("pq").agg(n=("x5", "size"), x5=("x5", "mean"), push=("push", "mean"), stretch=("stretch", "mean"))
    out["upper half by coin"] = up.groupby("coin").x5.agg(["size", "mean"])
    out["upper half by year"] = up.groupby("year").x5.agg(["size", "mean"])
    out["lower half by year"] = lo.groupby("year").x5.agg(["size", "mean"])
    # day-clustered t for push slope
    g = df.dropna(subset=["push"]).copy()
    lr = stats.linregress(g.push, g.x5)
    g["e"] = g.x5 - (lr.intercept + lr.slope * g.push)
    g["xc"] = g.push - g.push.mean()
    sc = (g.xc * g.e).groupby(g.day).sum()
    se = np.sqrt((sc ** 2).sum()) / (g.xc ** 2).sum()
    out["push slope day-clustered t"] = pd.Series({"t": lr.slope / se, "days": g.day.nunique()})
    return out
