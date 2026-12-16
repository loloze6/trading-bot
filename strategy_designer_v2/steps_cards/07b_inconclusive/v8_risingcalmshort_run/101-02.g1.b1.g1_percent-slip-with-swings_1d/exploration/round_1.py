def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10, 20]
    rows = []
    for coin, wins in bars.items():
        # coin's mean h-bar return over all windows, non-overlapping grid
        drift = {}
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            hi = c.rolling(20, min_periods=20).max()
            depth = 1 - c / hi
            vol = c.pct_change().rolling(30, min_periods=30).std()
            ret5 = c / c.shift(5) - 1
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            for i in range(0, len(df), 10):
                if not rc.iloc[i] or not (depth.iloc[i] > 0) or np.isnan(vol.iloc[i]):
                    continue
                r = {"coin": coin, "win": w, "year": pd.Timestamp(df["timestamp"].iloc[i]).year,
                     "day": str(df["timestamp"].iloc[i])[:10], "depth": depth.iloc[i], "vol": vol.iloc[i],
                     "prod": depth.iloc[i] * vol.iloc[i], "zdepth": depth.iloc[i] / vol.iloc[i],
                     "ret5past": ret5.iloc[i], "fc": df["forecast"].iloc[i]}
                for h in H:
                    if i + h < len(df):
                        r[f"x{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[h]
                        r[f"r{h}"] = c.iloc[i + h] / c.iloc[i] - 1
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {"n cases": len(d), "n days": d["day"].nunique()}

    def slope_t(x, y, dd):
        m = x.notna() & y.notna()
        x, y, g = x[m], y[m], dd["day"][m]
        X = np.column_stack([np.ones(len(x)), x.values])
        b = np.linalg.lstsq(X, y.values, rcond=None)[0]
        e = y.values - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for gg in pd.unique(g):
            idx = (g == gg).values
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        G = g.nunique()
        V = XtXi @ meat @ XtXi * G / (G - 1)
        return b[1], b[1] / np.sqrt(V[1, 1]), int(m.sum())

    tab = []
    for var in ["depth", "vol", "prod", "zdepth", "ret5past"]:
        for h in H:
            b, t, n = slope_t(d[var], d[f"x{h}"], d)
            tab.append({"var": var, "h": h, "slope": b, "t": t, "n": n})
    out["slopes"] = pd.DataFrame(tab)
    for var in ["depth", "vol", "prod"]:
        d["q_" + var] = pd.qcut(d[var], 3, labels=["low", "mid", "high"])
        out["terciles " + var] = d.groupby("q_" + var)[["x5", "x10", "x20", "r10"]].agg(["mean", "count"]).round(4)
    out["by coin x10"] = d.groupby("coin")["x10"].agg(["mean", "count"]).round(4)
    out["by year x10"] = d.groupby("year")[["x10", "depth"]].agg(["mean", "count"]).round(4)
    # depth x vol 2x2
    d["dhi"] = d["depth"] > d["depth"].median()
    d["vhi"] = d["vol"] > d["vol"].median()
    out["depth hi x vol hi x10"] = d.groupby(["dhi", "vhi"])["x10"].agg(["mean", "count"]).round(4)
    out["depth hi x vol hi x20"] = d.groupby(["dhi", "vhi"])["x20"].agg(["mean", "count"]).round(4)
    return out
