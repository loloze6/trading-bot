def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True).copy()
            o, h, l, c = df["open"], df["high"], df["low"], df["close"]
            rng = (h - l).rolling(20, min_periods=20).mean()
            wick = (np.minimum(o, c) - l) / rng
            body = (c - o) / rng
            yr = pd.to_datetime(df["timestamp"]).dt.year
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            n = len(df)
            H = 3
            for i in range(0, n - H, H):
                rows.append(dict(coin=coin, win=w, year=yr[i], day=day[i],
                                 ret=c[i+H]/c[i]-1, wick=wick[i], body=body[i],
                                 reg=(df["regime_trend"][i]=="rising") and (df["regime_agitation"][i]=="agitated")))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby("coin")["ret"].transform("mean")
    d["ex"] = d["ret"] - d["drift"]
    r = d[d.reg & d.wick.notna()].copy()
    out = {}
    def clus_t(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 15: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        X = np.column_stack([np.ones(len(g)), g[x].values]); y = g["ex"].values
        b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2,2))
        for _, idx in g.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        G = g["day"].nunique()
        V = XtXi @ meat @ XtXi * G/(G-1) * (len(g)-1)/(len(g)-2)
        return pd.Series(dict(n=len(g), slope=b[1], t=b[1]/np.sqrt(V[1,1])))
    r["down"] = r.body < 0
    out["slope_by_daycolor"] = r.groupby("down").apply(lambda g: clus_t(g, "wick"))
    out["slope_all"] = clus_t(r, "wick")
    dn = r[r.down]
    out["down_by_coin"] = dn.groupby("coin").apply(lambda g: clus_t(g, "wick"))
    out["down_by_year"] = dn.groupby("year").apply(lambda g: clus_t(g, "wick"))
    dn = dn.copy(); dn["q"] = pd.qcut(dn.wick.rank(method="first"), 3, labels=["low","mid","top"])
    out["down_terciles"] = dn.groupby("q").agg(ex=("ex","mean"), tot=("ret","mean"), n=("ex","size"), wick=("wick","mean"))
    # top quintile robustness by year/coin in all regime cases
    r["q5"] = pd.qcut(r.wick.rank(method="first"), 5, labels=False)
    out["top_q5_by_year"] = r[r.q5==4].groupby("year")["ex"].agg(["mean","count"])
    out["top_q5_by_coin"] = r[r.q5==4].groupby("coin")["ex"].agg(["mean","count"])
    tq = r[r.q5==4]["ex"]; oq = r[r.q5<4]["ex"]
    out["top_q5_vs_rest_welch_t"] = float(stats.ttest_ind(tq, oq, equal_var=False).statistic)
    # without 2017
    out["slope_excl_2017"] = clus_t(r[r.year!=2017], "wick")
    out["down_slope_excl_2017"] = clus_t(r[(r.year!=2017)&r.down], "wick")
    return out
