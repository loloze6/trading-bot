def explore(data):
    import numpy as np, pandas as pd
    def cl_ols(y, X, g):
        X = np.column_stack([np.ones(len(y))] + list(X))
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        meat = np.zeros((X.shape[1], X.shape[1]))
        G = pd.unique(g)
        for k in G:
            m = g == k
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        nG, n, p = len(G), len(y), X.shape[1]
        corr = nG / (nG - 1) * (n - 1) / (n - p) if nG > 1 else 1
        V = XtX @ meat @ XtX * corr
        return beta, np.sqrt(np.diag(V)), nG
    out = {}
    regs, buckets, coins, years = [], [], [], []
    for h in (5, 10, 20):
        rows, allr = [], []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = pd.Series(b["close"].astype(float).values)
                n = len(c)
                r1 = c.pct_change()
                ret20 = c.pct_change(20).values
                sd20 = r1.rolling(20).std().values
                sd60 = r1.rolling(60).std().values
                rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
                day = pd.to_datetime(b["timestamp"]).dt.date.astype(str).values
                yr = pd.to_datetime(b["timestamp"]).dt.year.values
                for i in range(0, n - h, h):
                    allr.append((coin, c[i + h] / c[i] - 1))
                    if rc[i] and i >= 20 and np.isfinite(sd20[i]):
                        rows.append(dict(coin=coin, day=day[i], year=yr[i], f=c[i + h] / c[i] - 1,
                                         ret20=ret20[i], sd20=sd20[i], sd60=sd60[i]))
        df = pd.DataFrame(rows)
        dr = pd.DataFrame(allr, columns=["coin", "r"]).groupby("coin")["r"].mean()
        df["x"] = df["f"] - df["coin"].map(dr)
        df["scaled"] = df["ret20"] / (df["sd20"] * np.sqrt(20))
        df["lsd"] = np.log(df["sd20"])
        g = df["day"].values
        for name, cols in (("scaled|ret20", ["scaled", "ret20"]), ("scaled alone", ["scaled"]),
                           ("ret20 alone", ["ret20"]), ("logsd20|ret20", ["lsd", "ret20"])):
            s = df.dropna(subset=cols + ["x"])
            be, se, nG = cl_ols(s["x"].values, [s[k].values for k in cols], s["day"].values)
            regs.append(dict(h=h, model=name, slope=be[1], t=be[1] / se[1], n=len(s), days=nG))
        q = pd.qcut(df["scaled"].rank(method="first"), 4, labels=False)
        gg = df.groupby(q).agg(n=("x", "size"), x_pct=("x", lambda s: s.mean() * 100),
                               f_pct=("f", lambda s: s.mean() * 100), scaled=("scaled", "mean"),
                               ret20=("ret20", "mean"), sd20=("sd20", "mean"))
        gg["h"] = h
        buckets.append(gg.reset_index())
        for k, s in df.groupby("coin"):
            if len(s) >= 10:
                coins.append(dict(h=h, coin=k, n=len(s), corr=s["scaled"].corr(s["x"]),
                                  hi_minus_lo=(s.loc[s["scaled"] > s["scaled"].median(), "x"].mean()
                                               - s.loc[s["scaled"] <= s["scaled"].median(), "x"].mean()) * 100))
        for k, s in df.groupby("year"):
            if len(s) >= 8:
                years.append(dict(h=h, year=k, n=len(s), corr=s["scaled"].corr(s["x"]),
                                  hi_minus_lo=(s.loc[s["scaled"] > s["scaled"].median(), "x"].mean()
                                               - s.loc[s["scaled"] <= s["scaled"].median(), "x"].mean()) * 100))
    out["regs_clustered"] = pd.DataFrame(regs).round(4)
    out["quartiles_scaled"] = pd.concat(buckets).round(3)
    out["by_coin"] = pd.DataFrame(coins).round(3)
    out["by_year"] = pd.DataFrame(years).round(3)
    return out
