def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in (1, 2, 3):
            allr = []
            for w, b in wins.items():
                c = b["close"].values.astype(float)
                idx = np.arange(0, len(c) - h, h)
                allr.extend(list(c[idx + h] / c[idx] - 1))
            drift[h] = np.mean(allr) if allr else np.nan
        sdh = {}
        for h in (1, 2, 3):
            allr = []
            for w, b in wins.items():
                c = b["close"].values.astype(float)
                idx = np.arange(0, len(c) - h, h)
                allr.extend(list(c[idx + h] / c[idx] - 1))
            sdh[h] = np.std(allr, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            r = pd.Series(c).pct_change()
            sd = r.rolling(30, min_periods=20).std()
            sf = (-r).clip(lower=0) / sd
            ts = pd.to_datetime(b["timestamp"])
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            for h in (1, 2, 3):
                for i in range(0, len(c) - h, h):
                    if not fa[i] or not (sf.iloc[i] > 0):
                        continue
                    rows.append(dict(coin=coin, h=h, day=ts.iloc[i].normalize(), sf=sf.iloc[i],
                                     ex=c[i + h] / c[i] - 1 - drift[h], tot=c[i + h] / c[i] - 1,
                                     strength=(c[i + h] / c[i] - 1 - drift[h]) / sdh[h],
                                     d23=(c[i + h] / c[i + 1] - 1) if h > 1 else np.nan))
    df = pd.DataFrame(rows).dropna(subset=["sf", "ex"])
    out = {}

    def clus(g):
        x = g.sf.values; y = g.ex.values; n = len(g)
        X = np.column_stack([np.ones(n), x])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        sc = pd.DataFrame(X * e[:, None]).groupby(g.day.values).sum().values
        G = len(sc)
        V = XtXi @ (sc.T @ sc) @ XtXi * G / (G - 1) * (n - 1) / (n - 2)
        dd = g.groupby("day").ex.sum()
        tm = g.ex.mean() / (dd.std(ddof=1) * np.sqrt(G) / n)
        return pd.Series(dict(n=n, days=G, slope=beta[1], slope_t_clus=beta[1] / np.sqrt(V[1, 1]),
                              mean_ex=g.ex.mean(), t_mean=tm, mean_tot=g.tot.mean(),
                              strength=g.strength.mean(), mean_d2_to_h=g.d23.mean()))
    out["FA down days, clustered, by horizon"] = df.groupby("h").apply(clus)
    g = df[df.h == 1].copy()
    g["half"] = np.where(g.sf >= g.sf.median(), "upper half of fall", "lower half")
    out["FA h1 by half of scaled fall"] = g.groupby("half").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_tot=("tot", "mean"))
    return out
