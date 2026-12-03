def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    out = {}
    rows = []
    for h in [3, 5, 7, 10, 15]:
        for coin, wins in bars.items():
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(df) - h, h)
                allr.append(c[idx + h] / c[idx] - 1)
            allr = np.concatenate(allr)
            mu, sd = np.nanmean(allr), np.nanstd(allr, ddof=1)
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                c = df["close"].values
                idx = np.arange(0, len(df) - h, h)
                r = c[idx + h] / c[idx] - 1
                sub = df.iloc[idx]
                inreg = ((sub["regime_trend"] == "rising") & (sub["regime_agitation"] == "calm")).values
                sma = df["close"].rolling(20).mean()
                dist = (df["close"] / sma - 1).values[idx]
                day = pd.to_datetime(sub["timestamp"]).dt.floor("D").values
                yr = pd.to_datetime(sub["timestamp"]).dt.year.values
                for k in range(len(idx)):
                    if inreg[k]:
                        rows.append(dict(h=h, coin=coin, day=day[k], year=yr[k], f=sub["forecast"].values[k],
                                         dist=dist[k], r=r[k], ex=r[k] - mu, st=(r[k] - mu) / sd))
    D = pd.DataFrame(rows).dropna(subset=["f", "ex"])

    def clus(g, x="f"):
        g = g.dropna(subset=[x])
        if len(g) < 10 or g[x].std() == 0:
            return pd.Series(dict(n=len(g), days=g["day"].nunique(), slope=np.nan, t_clu=np.nan))
        X = np.column_stack([np.ones(len(g)), g[x].values])
        y = g["ex"].values
        XtX = np.linalg.inv(X.T @ X)
        b = XtX @ X.T @ y
        e = y - X @ b
        sc = pd.DataFrame(X * e[:, None]).groupby(g["day"].values).sum().values
        G = sc.shape[0]
        V = XtX @ (sc.T @ sc) @ XtX * G / (G - 1)
        return pd.Series(dict(n=len(g), days=G, slope=b[1], t_clu=b[1] / np.sqrt(V[1, 1])))
    out["clustered slope by horizon (forecast)"] = D.groupby("h").apply(clus)
    out["clustered slope by horizon, dist<=0.2"] = D[D.dist <= 0.2].groupby("h").apply(clus)
    out["clustered slope by horizon, dist raw"] = D.groupby("h").apply(lambda g: clus(g, "dist"))

    def size(g):
        p = g[g.f > 0]
        s = p.groupby("day")["ex"].sum()
        t = p["ex"].mean() / (s.std(ddof=1) * np.sqrt(len(s)) / len(p)) if len(s) > 1 else np.nan
        return pd.Series(dict(n=len(p), unusual=p["ex"].mean(), total=p["r"].mean(), strength=p["st"].mean(), t=t))
    out["size of positive-forecast cases by horizon"] = D.groupby("h").apply(size)
    D5 = D[D.h == 5]
    out["h5 clustered by year"] = D5.groupby("year").apply(clus)
    out["h5 clustered by coin"] = D5.groupby("coin").apply(clus)
    D5 = D5.assign(fq=pd.cut(D5["f"], [-0.1, 0.001, 5, 10, 21], labels=["0", "0-5", "5-10", "10-20"]))
    out["h5 by forecast bin"] = D5.groupby("fq").agg(n=("ex", "size"), ex=("ex", "mean"), tot=("r", "mean"), st=("st", "mean"))
    return out
