def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    gapcol = "debug_info.components.funding_gap.last_history_value"
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(df)
            for h in (3, 7, 14):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h,
                                     ret=c[i+h]/c[i]-1,
                                     gap=df[gapcol].iloc[i],
                                     trend=df["regime_trend"].iloc[i],
                                     agit=df["regime_agitation"].iloc[i],
                                     past7=(c[i]/c[i-7]-1) if i >= 7 else np.nan,
                                     dkey=str(df["timestamp"].iloc[i])[:10]))
    R = pd.DataFrame(rows).dropna(subset=["gap"])
    R["ex"] = R["ret"] - R.groupby(["coin", "h"])["ret"].transform("mean")
    R["z"] = R.groupby("h")["gap"].transform(lambda s: (s - s.mean()) / s.std())
    def clus(g, x="z"):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10: return pd.Series({"n": len(g), "days": g.dkey.nunique(), "slope": np.nan, "t": np.nan})
        X = np.column_stack([np.ones(len(g)), g[x].values]); y = g["ex"].values
        XtX = np.linalg.inv(X.T @ X); b = XtX @ X.T @ y; e = y - X @ b
        meat = np.zeros((2, 2))
        for _, idx in g.reset_index(drop=True).groupby("dkey").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        G = g.dkey.nunique(); k = 2; nn = len(g)
        V = XtX @ meat @ XtX * G/(G-1) * (nn-1)/(nn-k)
        return pd.Series({"n": nn, "days": G, "slope": b[1], "t": b[1]/np.sqrt(V[1, 1])})
    out = {}
    out["slope ex on gap z (clustered) by h"] = R.groupby("h").apply(clus)
    out["by h x window"] = R.groupby(["h", "win"]).apply(clus)
    out["by h x trend"] = R[R.trend != "unknown"].groupby(["h", "trend"]).apply(clus)
    out["by h x agitation"] = R.groupby(["h", "agit"]).apply(clus)
    out["corr gap vs past7"] = R[R.h == 7][["gap", "past7"]].corr().iloc[0, 1]
    R["p7z"] = R.groupby("h")["past7"].transform(lambda s: (s - s.mean()) / s.std())
    out["slope ex on past7 z by h"] = R.groupby("h").apply(lambda g: clus(g, "p7z"))
    def two(g):
        g = g.dropna(subset=["z", "p7z", "ex"])
        X = np.column_stack([np.ones(len(g)), g.z, g.p7z]); b = np.linalg.lstsq(X, g.ex, rcond=None)[0]
        return pd.Series({"b_gap": b[1], "b_past7": b[2], "n": len(g)})
    out["joint gap+past7 by h"] = R.groupby("h").apply(two)
    R["side"] = np.where(R.gap > 0, "funding below avg", "funding above avg")
    out["by side: slope on |z| by h"] = R.assign(az=R.z.abs()).groupby(["h", "side"]).apply(lambda g: clus(g, "az"))
    out["by side mean ex"] = R.groupby(["h", "side"])["ex"].agg(["count", "mean"])
    return out
