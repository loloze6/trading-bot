def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    fc = "debug_info.components.swing_rise.post_pipeline_value"
    raw = "debug_info.components.swing_rise.last_history_value"
    horizons = [1, 3, 5, 10, 20]
    # coin mean h-return over non-overlapping grid of all windows
    means = {}
    for coin, ws in bars.items():
        for h in horizons:
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            means[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            r1 = pd.Series(c).pct_change()
            up20 = (r1 > 0).astype(float).rolling(20).mean().values
            ret20 = pd.Series(c).pct_change(20).values
            sd20 = r1.rolling(20).std().values
            for i in range(0, n, 5):
                if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "calm":
                    continue
                f = b.loc[i, fc] if fc in b.columns else np.nan
                if not (f > 0):
                    continue
                d = dict(coin=coin, window=w, f=f, raw=b.loc[i, raw], up20=up20[i], ret20=ret20[i],
                         sd20=sd20[i], day=str(b.loc[i, "timestamp"])[:10],
                         year=pd.Timestamp(b.loc[i, "timestamp"]).year)
                for h in horizons:
                    d[f"x{h}"] = (c[i + h] / c[i] - 1 - means[(coin, h)]) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    out["n cases"] = len(df)

    def ols_t(y, X, cl):
        m = ~(np.isnan(y) | np.isnan(X).any(1))
        y, X, cl = y[m], X[m], cl[m]
        X = np.column_stack([np.ones(len(y)), X])
        XtXi = np.linalg.inv(X.T @ X)
        beta = XtXi @ X.T @ y
        e = y - X @ beta
        meat = np.zeros((X.shape[1],) * 2)
        for g in np.unique(cl):
            s = X[cl == g].T @ e[cl == g]
            meat += np.outer(s, s)
        G = len(np.unique(cl))
        V = XtXi @ meat @ XtXi * G / (G - 1)
        return beta, beta / np.sqrt(np.diag(V)), len(y)

    hr = []
    for h in horizons:
        y = df[f"x{h}"].values.astype(float)
        b1, t1, n1 = ols_t(y, df[["f", "ret20"]].values.astype(float), df["day"].values)
        b2, t2, _ = ols_t(y, df[["f"]].values.astype(float), df["day"].values)
        b3, t3, _ = ols_t(y, df[["up20", "ret20"]].values.astype(float), df["day"].values)
        b4, t4, _ = ols_t(y, df[["raw", "ret20"]].values.astype(float), df["day"].values)
        hr.append(dict(h=h, n=n1, mean_x=np.nanmean(y), t_mean=stats.ttest_1samp(y[~np.isnan(y)], 0).statistic,
                       t_f_ctrl=t1[1], t_ret20_ctrl=t1[2], t_f_alone=t2[1], t_up20_ctrl=t3[1], t_raw_ctrl=t4[1]))
    out["by horizon (day-clustered t)"] = pd.DataFrame(hr)
    df["fq"] = pd.qcut(df["f"], 3, labels=["low", "mid", "high"])
    df["rq"] = pd.qcut(df["raw"], 3, labels=["low", "mid", "high"])
    df["uq"] = pd.qcut(df["up20"].rank(method="first"), 3, labels=["low", "mid", "high"])
    for k in ["fq", "rq", "uq"]:
        g = df.groupby(k)
        out[f"by {k}"] = pd.DataFrame({"n": g.size(), "x5": g["x5"].mean(), "x10": g["x10"].mean(),
                                       "x20": g["x20"].mean(), "ret20": g["ret20"].mean(), "f": g["f"].mean()})
    g = df.groupby("coin")
    out["by coin"] = pd.DataFrame({"n": g.size(), "x5": g["x5"].mean(), "x20": g["x20"].mean(),
                                   "corr_f_x5": g.apply(lambda d: d["f"].corr(d["x5"]))})
    g = df.groupby("year")
    out["by year"] = pd.DataFrame({"n": g.size(), "x5": g["x5"].mean(), "x20": g["x20"].mean(),
                                   "corr_f_x5": g.apply(lambda d: d["f"].corr(d["x5"]))})
    out["corr f raw up20 ret20"] = df[["f", "raw", "up20", "ret20", "sd20"]].corr()
    return out
