def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [10, 15, 20, 30]
    rows = []
    for coin, wins in bars.items():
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
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            for i in range(0, len(df), 20):
                if not rc.iloc[i] or not (depth.iloc[i] > 0) or np.isnan(vol.iloc[i]):
                    continue
                r = {"coin": coin, "win": w, "year": pd.Timestamp(df["timestamp"].iloc[i]).year,
                     "day": str(df["timestamp"].iloc[i])[:10], "depth": depth.iloc[i], "vol": vol.iloc[i],
                     "prod": depth.iloc[i] * vol.iloc[i], "zdepth": depth.iloc[i] / vol.iloc[i]}
                for h in H:
                    if i + h < len(df):
                        r[f"x{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[h]
                rows.append(r)
    d = pd.DataFrame(rows)

    def slope_t(dd, var, y):
        m = dd[var].notna() & dd[y].notna()
        x, yy, g = dd[var][m], dd[y][m], dd["day"][m]
        if m.sum() < 8:
            return np.nan, np.nan, int(m.sum())
        X = np.column_stack([np.ones(len(x)), x.values])
        b = np.linalg.lstsq(X, yy.values, rcond=None)[0]
        e = yy.values - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for gg in pd.unique(g):
            idx = (g == gg).values
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        G = g.nunique()
        V = XtXi @ meat @ XtXi * G / (G - 1)
        return b[1], b[1] / np.sqrt(V[1, 1]), int(m.sum())

    out = {"n cases grid20": len(d), "n days": d["day"].nunique()}
    tab = []
    for var in ["depth", "prod", "zdepth"]:
        for h in H:
            b, t, n = slope_t(d, var, f"x{h}")
            tab.append({"var": var, "h": h, "slope": b, "t": t, "n": n})
    out["slopes grid20"] = pd.DataFrame(tab)
    tab = []
    for yr in sorted(d["year"].unique()):
        for var in ["depth", "prod"]:
            b, t, n = slope_t(d[d["year"] == yr], var, "x20")
            b2, t2, n2 = slope_t(d[d["year"] != yr], var, "x20")
            tab.append({"year": yr, "var": var, "t_in": t, "n_in": n, "t_without": t2, "n_without": n2})
    out["by year x20"] = pd.DataFrame(tab)
    tab = []
    for cn in sorted(d["coin"].unique()):
        for var in ["depth", "prod"]:
            b2, t2, n2 = slope_t(d[d["coin"] != cn], var, "x20")
            tab.append({"coin out": cn, "var": var, "t_without": t2, "n": n2})
    out["coin out x20"] = pd.DataFrame(tab)
    d["q"] = pd.qcut(d["prod"], 3, labels=["low", "mid", "high"])
    out["prod terciles x10 x20 x30"] = d.groupby("q")[["x10", "x20", "x30"]].agg(["mean", "count"]).round(4)
    d["qd"] = pd.qcut(d["depth"], 3, labels=["low", "mid", "high"])
    out["depth terciles by year x20"] = d.groupby(["year", "qd"])["x20"].mean().unstack().round(4)
    return out
