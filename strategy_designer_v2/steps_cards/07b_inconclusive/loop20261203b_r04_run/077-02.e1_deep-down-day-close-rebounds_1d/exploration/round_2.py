def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            allr.append(c[1:] / c[:-1] - 1)
        mu = np.nanmean(np.concatenate(allr)) if allr else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            hi = df["high"].astype(float)
            ret = pd.Series(c).pct_change()
            sd = ret.rolling(20, min_periods=20).std().values
            hh = hi.rolling(20, min_periods=20).max().values
            depth = (c / hh - 1) / sd
            f = df["forecast"].astype(float).values
            rt = df["regime_trend"].values
            ra = df["regime_agitation"].values
            n = len(df)
            ts = pd.to_datetime(df["timestamp"])
            for i in range(1, n - 1):
                if not (rt[i] == "falling" and ra[i] == "agitated"):
                    continue
                if np.isnan(depth[i]):
                    continue
                r = {"coin": coin, "win": w, "year": ts.iloc[i].year, "day": str(ts.iloc[i].date()),
                     "f": f[i], "depth": -depth[i], "dayret": c[i] / c[i-1] - 1, "down": c[i] < c[i-1]}
                for h in (1, 2, 3, 5):
                    r[f"r{h}"] = c[i+h] / c[i] - 1 - h * mu if i + h < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    def clslope(g, x, y):
        g = g.dropna(subset=[x, y])
        if len(g) < 15:
            return pd.Series({"n": len(g), "slope": np.nan, "t_cl": np.nan, "mean": g[y].mean()})
        X = np.column_stack([np.ones(len(g)), g[x].values])
        Y = g[y].values
        b = np.linalg.lstsq(X, Y, rcond=None)[0]
        e = Y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, idx in g.groupby("day").indices.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        V = XtXi @ meat @ XtXi
        G = g["day"].nunique()
        V *= G / max(G - 1, 1)
        return pd.Series({"n": len(g), "days": G, "slope": b[1], "t_cl": b[1] / np.sqrt(V[1, 1]), "mean": Y.mean()})
    dn = d[(d["down"]) & (d["f"] > 0)]
    out["down_f_by_h"] = pd.DataFrame({h: clslope(dn, "f", h) for h in ("r1", "r2", "r3", "r5")}).T
    out["all_regime_depth_by_h"] = pd.DataFrame({h: clslope(d, "depth", h) for h in ("r1", "r2", "r3", "r5")}).T
    out["down_depth_by_h"] = pd.DataFrame({h: clslope(d[d["down"]], "depth", h) for h in ("r1", "r3")}).T
    out["up_depth_by_h"] = pd.DataFrame({h: clslope(d[~d["down"]], "depth", h) for h in ("r1", "r3")}).T
    dn = dn.copy()
    dn["fq"] = pd.qcut(dn["f"], 5, labels=False, duplicates="drop")
    out["down_by_fq"] = dn.groupby("fq").agg(n=("r1", "size"), f=("f", "mean"), depth=("depth", "mean"),
                                             r1=("r1", "mean"), r2=("r2", "mean"), r3=("r3", "mean"), r5=("r5", "mean"))
    d2 = d.copy()
    d2["dq"] = pd.qcut(d2["depth"], 5, labels=False, duplicates="drop")
    out["all_by_depthq"] = d2.groupby("dq").agg(n=("r1", "size"), depth=("depth", "mean"), r1=("r1", "mean"),
                                                r3=("r3", "mean"), r5=("r5", "mean"))
    out["down_by_coin"] = dn.groupby("coin").apply(lambda g: clslope(g, "f", "r1"))
    out["down_by_year"] = dn.groupby("year").apply(lambda g: clslope(g, "f", "r1"))
    out["down_by_win"] = dn.groupby("win").apply(lambda g: clslope(g, "f", "r1"))
    dn["dq"] = pd.qcut(dn["dayret"], 4, labels=False, duplicates="drop")
    out["down_by_dayret_q"] = dn.groupby("dq").agg(n=("r1", "size"), dayret=("dayret", "mean"), f=("f", "mean"),
                                                   r1=("r1", "mean"), r3=("r3", "mean"))
    out["corr_f_depth"] = float(dn[["f", "depth"]].corr().iloc[0, 1])
    return out
