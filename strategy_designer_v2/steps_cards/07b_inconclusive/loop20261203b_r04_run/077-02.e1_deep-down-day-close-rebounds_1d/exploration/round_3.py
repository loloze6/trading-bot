def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            allr.append(c[1:] / c[:-1] - 1)
        mu = np.nanmean(np.concatenate(allr))
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            ret = pd.Series(c).pct_change()
            sd = ret.rolling(20, min_periods=20).std().values
            f = df["forecast"].astype(float).values
            rt = df["regime_trend"].values; ra = df["regime_agitation"].values
            ts = pd.to_datetime(df["timestamp"]); n = len(df)
            for i in range(1, n - 1):
                if not (rt[i] == "falling" and ra[i] == "agitated"):
                    continue
                if not (c[i] < c[i-1]) or np.isnan(sd[i]):
                    continue
                r = {"coin": coin, "win": w, "day": str(ts.iloc[i].date()), "f": f[i],
                     "fall": -(c[i] / c[i-1] - 1), "fallsd": -(c[i] / c[i-1] - 1) / sd[i]}
                for h in (1, 3):
                    r[f"r{h}"] = c[i+h] / c[i] - 1 - h * mu if i + h < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    def clslope(g, x, y):
        g = g.dropna(subset=[x, y])
        X = np.column_stack([np.ones(len(g)), g[x].values]); Y = g[y].values
        b = np.linalg.lstsq(X, Y, rcond=None)[0]; e = Y - X @ b
        XtXi = np.linalg.inv(X.T @ X); meat = np.zeros((2, 2))
        for _, idx in g.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        G = g["day"].nunique(); V = XtXi @ meat @ XtXi * G / max(G - 1, 1)
        se_int = np.sqrt(V[0, 0])
        return pd.Series({"n": len(g), "days": G, "slope": b[1], "t_slope": b[1] / np.sqrt(V[1, 1])})
    def clmean(g, y):
        g = g.dropna(subset=[y]); m = g[y].mean()
        dev = (g[y] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(g)
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean": m, "t": m / se})
    out = {}
    out["mean_excess"] = pd.DataFrame({h: clmean(d, h) for h in ("r1", "r3")}).T
    out["slope_on_fall"] = pd.DataFrame({h: clslope(d, "fall", h) for h in ("r1", "r3")}).T
    out["slope_on_fallsd"] = pd.DataFrame({h: clslope(d, "fallsd", h) for h in ("r1", "r3")}).T
    out["slope_on_f"] = pd.DataFrame({h: clslope(d[d["f"] > 0], "f", h) for h in ("r1", "r3")}).T
    out["share_f_pos"] = float((d["f"] > 0).mean())
    return out
