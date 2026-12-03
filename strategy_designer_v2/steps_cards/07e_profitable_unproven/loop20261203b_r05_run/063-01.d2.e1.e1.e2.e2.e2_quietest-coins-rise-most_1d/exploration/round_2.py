def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            g = b.groupby("day").last().reset_index()
            g["coin"] = coin; g["win"] = w; g["year"] = g["day"].dt.year
            g["pos"] = np.arange(len(g))
            r1 = g["close"].pct_change()
            g["f10"] = g["close"].shift(-10) / g["close"] - 1
            g["f5"] = g["close"].shift(-5) / g["close"] - 1
            g["f20"] = g["close"].shift(-20) / g["close"] - 1
            g["r10past"] = g["close"] / g["close"].shift(10) - 1
            g["r20past"] = g["close"] / g["close"].shift(20) - 1
            g["vol30"] = r1.rolling(30).std()
            g["r10z"] = g["r10past"] / (g["vol30"] * np.sqrt(10))
            g["r20z"] = g["r20past"] / (g["vol30"] * np.sqrt(20))
            hi = g["close"].rolling(20).max(); lo = g["close"].rolling(20).min()
            g["rangepos"] = (g["close"] - lo) / (hi - lo)
            rows.append(g)
    d = pd.concat(rows, ignore_index=True)
    drift = d[d["pos"] % 10 == 0].groupby("coin")["f10"].mean()
    d["x10"] = d["f10"] - d["coin"].map(drift)
    d["inreg"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
    # coin's own vol30 vs its regime median
    d["vol_rel"] = d["vol30"] / d.groupby("coin")["vol30"].transform("median") - 1
    out = {}
    grid = d[d["inreg"] & (d["pos"] % 10 == 0)].dropna(subset=["x10"]).copy()
    def clus(col, df, y="x10"):
        df = df.dropna(subset=[col, y])
        x = df[col].values; yy = df[y].values
        X = np.column_stack([np.ones(len(x)), x])
        beta = np.linalg.lstsq(X, yy, rcond=None)[0]
        e = yy - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, idx in df.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        G = df["day"].nunique()
        V = XtXi @ meat @ XtXi * G / (G - 1)
        return pd.Series({"slope": beta[1], "t": beta[1] / np.sqrt(V[1, 1]), "n": len(df), "days": G, "corr": np.corrcoef(x, yy)[0, 1]})
    out["grid slopes of x10 (explore, regime)"] = pd.DataFrame({c: clus(c, grid) for c in ["forecast", "vol30", "vol_rel", "r10past", "r20past", "r10z", "r20z", "rangepos"]}).T.round(4)
    out["corr forecast with states (grid)"] = grid[["forecast", "vol30", "vol_rel", "r10past", "r20z", "rangepos"]].corr()["forecast"].round(3)
    gz = grid.dropna(subset=["r20z"])
    q = pd.qcut(gz["r20z"].rank(method="first"), 4, labels=False)
    out["r20z quartile -> x10, f5, f20"] = gz.groupby(q).agg(n=("x10", "size"), r20z=("r20z", "mean"), x10=("x10", "mean"), f5=("f5", "mean"), f20=("f20", "mean")).round(4)
    # r20z sign split by window halves (stability)
    gz["half"] = np.where(gz["year"] <= 2019, "to2019", "2020on")
    out["r20z slope by period"] = pd.DataFrame({h: clus("r20z", sub) for h, sub in gz.groupby("half")}).T.round(4)
    out["forecast slope by period"] = pd.DataFrame({h: clus("forecast", sub) for h, sub in grid.assign(half=np.where(grid["year"] <= 2019, "to2019", "2020on")).groupby("half")}).T.round(4)
    out["forecast slope excl ZEC"] = clus("forecast", grid[grid["coin"] != "ZECUSD"]).round(4)
    out["r20z slope excl ZEC"] = clus("r20z", gz[gz["coin"] != "ZECUSD"]).round(4)
    # book: daily book return concentration: top 10 days share
    dd = d[d["inreg"]].copy()
    dd["book_next"] = dd.groupby(["coin", "win"])["postRebalance_total_value"].shift(-1) / dd["postRebalance_total_value"] - 1
    day = dd.dropna(subset=["book_next"]).groupby("day")["book_next"].mean().sort_values()
    out["book concentration"] = pd.Series({"total_sum": day.sum(), "top10_sum": day.tail(10).sum(), "bottom10_sum": day.head(10).sum(), "mean_ex_top10_bps": day.iloc[:-10].mean() * 1e4, "n": len(day)})
    # days since regime start: early vs late
    dd["newreg"] = (dd.groupby(["coin", "win"])["day"].diff().dt.days != 1).cumsum()
    dd["age"] = dd.groupby("newreg").cumcount()
    gr = dd[dd["pos"] % 10 == 0].dropna(subset=["x10"])
    out["regime age quartile -> x10"] = gr.groupby(pd.qcut(gr["age"].rank(method="first"), 4, labels=False)).agg(n=("x10", "size"), age=("age", "mean"), x10=("x10", "mean")).round(4)
    out["age slope"] = clus("age", gr).round(4)
    return out
