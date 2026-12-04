def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    drift = {}
    for coin, wins in bars.items():
        for h in (5, 10):
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs)
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.reset_index(drop=True)
            c = d["close"]
            ret1 = c.pct_change()
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            vol60 = ret1.rolling(60).std()
            up20 = (ret1 > 0).astype(float).rolling(20).mean()
            up10 = (ret1 > 0).astype(float).rolling(10).mean()
            rc = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            for h in (5, 10):
                for i in range(0, len(c) - h):
                    if not rc.iloc[i]:
                        continue
                    v = vol60.iloc[i]
                    rows.append(dict(coin=coin, h=h, i=i, day=str(pd.Timestamp(d["timestamp"].iloc[i]).date()),
                                     r5=r5.iloc[i], r5z=r5.iloc[i] / (v * np.sqrt(5)) if v > 0 else np.nan,
                                     r20z=r20.iloc[i] / (v * np.sqrt(20)) if v > 0 else np.nan,
                                     up20=up20.iloc[i], up10=up10.iloc[i], fc=d["forecast"].iloc[i],
                                     ex=c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)],
                                     exu=(c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]) / (v * np.sqrt(h)) if v > 0 else np.nan))
    R = pd.DataFrame(rows).dropna()
    out = {}
    def clus_ols(g, xs, y="ex"):
        X = np.column_stack([np.ones(len(g))] + [g[x].values for x in xs])
        yy = g[y].values
        XtX = np.linalg.inv(X.T @ X)
        b = XtX @ X.T @ yy
        e = yy - X @ b
        # cluster by day blocks of 10 days (overlap) -> use week-of-cluster by day string
        days = pd.to_datetime(g["day"]).values.astype("datetime64[D]").astype(int) // 10
        meat = np.zeros((X.shape[1], X.shape[1]))
        for k in np.unique(days):
            m = days == k
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        se = np.sqrt(np.diag(XtX @ meat @ XtX))
        return b, b / se, len(np.unique(days))
    res = []
    for h in (5, 10):
        g = R[R.h == h]
        for name, xs in [("r5", ["r5"]), ("r5z", ["r5z"]), ("fc", ["fc"]), ("up20", ["up20"]),
                         ("up20+r20z", ["up20", "r20z"]), ("up10+r5z", ["up10", "r5z"])]:
            b, t, nc = clus_ols(g, xs)
            res.append(dict(h=h, model=name, n=len(g), clusters=nc, b1=b[1], t1=t[1],
                            b2=b[2] if len(b) > 2 else np.nan, t2=t[2] if len(t) > 2 else np.nan))
    out["clustered_slopes_all_bars"] = pd.DataFrame(res)
    g = R[(R.h == 10)].copy()
    P = g[g.r5 > 0].copy()
    b, t, nc = clus_ols(P, ["r5z"])
    out["h10_long_side_r5z"] = pd.Series(dict(n=len(P), clusters=nc, slope=b[1], t=t[1]))
    P["q"] = pd.qcut(P["r5z"], 3, labels=False)
    out["h10_long_side_r5z_terciles"] = P.groupby("q").agg(n=("ex", "size"), r5z=("r5z", "mean"), r5=("r5", "mean"),
                                                         ex=("ex", "mean"), exu=("exu", "mean"))
    g["q"] = pd.qcut(g["r5z"], 5, labels=False)
    out["h10_r5z_quintiles_by_coin_ex"] = g.pivot_table(index="coin", columns="q", values="ex", aggfunc="mean")
    out["h10_counts_by_coin"] = g.groupby("coin").size()
    return out
