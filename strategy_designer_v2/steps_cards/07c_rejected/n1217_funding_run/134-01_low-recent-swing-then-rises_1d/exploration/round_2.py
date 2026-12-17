def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            n = len(b)
            r1 = pd.Series(c).pct_change()
            sw20 = r1.rolling(20).std().values
            sw60 = r1.rolling(60).std().values
            p = b["debug_info.components.swing_rank.last_history_value"].values if "debug_info.components.swing_rank.last_history_value" in b else np.full(n, np.nan)
            for h in (1, 3, 7, 14):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, ts=str(b["timestamp"].iloc[i])[:10],
                                     f=b["forecast"].iloc[i], p=p[i], r=c[i+h]/c[i]-1,
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     ratio=(sw20[i]/sw60[i]) if sw60[i] > 0 else np.nan,
                                     past7=(c[i]/c[i-7]-1) if i >= 7 else np.nan,
                                     past20=(c[i]/c[i-20]-1) if i >= 20 else np.nan))
    df = pd.DataFrame(rows)
    df["ex"] = df["r"] - df.groupby(["coin", "h"])["r"].transform("mean")
    def clus(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 30: return dict(n=len(g), slope=np.nan, t=np.nan)
        X = np.column_stack([np.ones(len(g)), g[x].values]); y = g["ex"].values
        XtX = np.linalg.inv(X.T @ X); bta = XtX @ X.T @ y; e = y - X @ bta
        meat = np.zeros((2, 2))
        for _, idx in g.reset_index(drop=True).groupby("ts").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        G = g["ts"].nunique(); N = len(g)
        V = XtX @ meat @ XtX * G/(G-1)*(N-1)/(N-2)
        return dict(n=N, dates=G, slope=bta[1], t=bta[1]/np.sqrt(V[1, 1]))
    out = {}
    res = []
    for h in (1, 3, 7, 14):
        g = df[df.h == h]
        for x in ("p", "ratio", "past7", "past20"):
            d = clus(g, x); d.update(h=h, x=x); res.append(d)
    out["clustered_slopes"] = pd.DataFrame(res)
    res = []
    for h in (3, 7, 14):
        for k, g in df[df.h == h].groupby("tr"):
            d = clus(g, "p"); d.update(h=h, trend=k); res.append(d)
    out["p_by_trend"] = pd.DataFrame(res)
    g = df[(df.h == 1)].dropna(subset=["p"]).copy()
    g["pq"] = pd.qcut(g["p"], 5, labels=False, duplicates="drop")
    out["h1_by_rank_quintile"] = g.groupby("pq").agg(n=("ex", "size"), p=("p", "mean"), ex=("ex", "mean"))
    g = df[(df.h == 3)].dropna(subset=["p"]).copy()
    g["pq"] = pd.qcut(g["p"], 5, labels=False, duplicates="drop")
    out["h3_by_rank_quintile"] = g.groupby("pq").agg(n=("ex", "size"), p=("p", "mean"), ex=("ex", "mean"))
    g = df[(df.h == 3)].dropna(subset=["p"]).copy()
    g["pq"] = pd.qcut(g["p"], 3, labels=False, duplicates="drop")
    out["h3_rank_tercile_by_coin"] = g.groupby(["coin", "pq"])["ex"].mean().unstack()
    return out
