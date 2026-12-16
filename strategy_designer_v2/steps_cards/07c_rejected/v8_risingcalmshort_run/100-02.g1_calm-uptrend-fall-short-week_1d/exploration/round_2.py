def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [5, 10, 20]
    drift, sd = {}, {}
    for coin, wins in data["bars"].items():
        for h in H:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
            sd[(coin, h)] = np.std(allr, ddof=1) if len(allr) > 1 else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            vol = r.rolling(30, min_periods=20).std()
            z1 = r / vol
            z3 = (c / c.shift(3) - 1) / (vol * np.sqrt(3))
            z5 = (c / c.shift(5) - 1) / (vol * np.sqrt(5))
            run20 = (c.shift(1) / c.shift(21) - 1) / (vol * np.sqrt(20))
            hi20 = c / c.rolling(20, min_periods=10).max() - 1
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            n = len(b)
            for h in H:
                for start in range(0, n - h, h):
                    for i in range(start, min(start + h, n - h)):
                        if reg.iloc[i] and not np.isnan(z1.iloc[i]):
                            fr = c.iloc[i + h] / c.iloc[i] - 1
                            rows.append(dict(coin=coin, h=h, z1=z1.iloc[i], z3=z3.iloc[i], z5=z5.iloc[i],
                                             run=run20.iloc[i], hi=hi20.iloc[i],
                                             ex=-(fr - drift[(coin, h)]),
                                             day=str(b["timestamp"].iloc[i])[:10]))
                            break
    df = pd.DataFrame(rows)
    out = {}
    def clus(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10:
            return (np.nan, np.nan, len(g))
        X = np.column_stack([np.ones(len(g)), g[x].values]); y = g["ex"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        S = pd.DataFrame(X * e[:, None]).groupby(g["day"].values).sum().values
        V = XtX @ (S.T @ S) @ XtX
        return (beta[1], beta[1] / np.sqrt(V[1, 1]), g["day"].nunique())
    res = []
    for h, g in df.groupby("h"):
        for x in ["z1", "z3", "z5", "run", "hi"]:
            s, t, nd = clus(g, x)
            res.append(dict(h=h, signal=x, slope=s, t_clustered=t, days=nd))
    out["slope of short excess (pos=decline) on signal, every regime bar, clustered by day"] = pd.DataFrame(res).round(4)
    for x in ["z3", "run", "hi"]:
        q = df.copy()
        q["qb"] = q.groupby("h")[x].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
        out[f"short excess by {x} quartile (0=lowest)"] = q.groupby(["h", "qb"]).agg(n=("ex", "size"), ex=("ex", "mean")).round(4)
    return out
