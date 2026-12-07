def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            inr = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            grp = (inr != inr.shift()).cumsum()
            age = inr.groupby(grp).cumsum()
            col = "debug_info.components.stretch_age.last_history_value"
            rec = pd.to_numeric(b[col], errors="coerce") if col in b.columns else pd.Series(np.nan, index=b.index)
            lr = np.log(c).diff()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D").astype("int64") // 86400_000_000_000,
                "inr": inr.values, "age": age.values, "rec": rec.values,
                "alloc": b["postRebalance_current_allocation"].astype(float).values,
                "r1": (c.shift(-1) / c - 1).values,
                "r5": (c.shift(-5) / c - 1).values,
                "r10": (c.shift(-10) / c - 1).values,
                "vol20": lr.rolling(20).std().values,
                "vol90": lr.rolling(90).std().values,
                "dd60": (c / c.rolling(60, min_periods=20).max() - 1).values,
                "sinceLow": (c.rolling(60, min_periods=20).apply(lambda x: len(x) - 1 - np.argmin(x), raw=True)).values,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    m5 = d[d["pos"] % 5 == 0].groupby("coin")["r5"].mean()
    d["x5"] = d["r5"] - d["coin"].map(m5)
    m10 = d[d["pos"] % 10 == 0].groupby("coin")["r10"].mean()
    d["x10"] = d["r10"] - d["coin"].map(m10)
    d["gain"] = d["alloc"] * d["r1"]
    d["volratio"] = d["vol20"] / d["vol90"]
    R = d[d["inr"]].copy()
    out = {}
    out["recorded vs my age"] = pd.Series({
        "n rec": R["rec"].notna().sum(), "corr": R[["rec", "age"]].corr().iloc[0, 1],
        "rec min": R["rec"].min(), "rec median": R["rec"].median(), "rec max": R["rec"].max(),
        "age max": R["age"].max(), "share rec==age": (R["rec"] == R["age"]).mean(),
        "mean rec-age": (R["rec"] - R["age"]).mean()})
    def clus_t(G, y, x):
        G = G.dropna(subset=[y, x])
        X = np.column_stack([np.ones(len(G)), G[x].values]); Y = G[y].values
        XtX = np.linalg.inv(X.T @ X); b = XtX @ X.T @ Y; e = Y - X @ b
        S = pd.DataFrame(X * e[:, None]).groupby(G["day"].values).sum().values
        g = len(S); V = XtX @ (S.T @ S) @ XtX * g / (g - 1)
        return b[1], b[1] / np.sqrt(V[1, 1]), len(G), g
    res = {}
    for h, y in [(5, "x5"), (10, "x10")]:
        Gd = R[R["pos"] % h == 0]
        for x in ["age", "rec", "dd60", "vol20", "volratio", "sinceLow"]:
            s, t, n, g = clus_t(Gd, y, x)
            res[f"h{h} {x}"] = {"slope": s, "t": t, "n": n, "days": g}
    out["grid slopes (explore)"] = pd.DataFrame(res).T
    G5 = R[R["pos"] % 5 == 0].dropna(subset=["x5"]).copy()
    G5["ab"] = pd.cut(G5["age"], [0, 10, 20, 40, 400])
    out["grid x5 by age band"] = G5.groupby("ab")["x5"].agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    G5["rb"] = pd.cut(G5["rec"], [0, 10, 20, 40, 80, 400])
    out["grid x5 by recorded age band"] = G5.groupby("rb")["x5"].agg(["count", "mean"])
    out["age band by window (x5 mean, n)"] = G5.groupby(["win", "ab"])["x5"].agg(["count", "mean"]).unstack()
    G5["vq"] = pd.qcut(G5["volratio"], 2, labels=["vr low", "vr high"])
    out["x5 by age x volratio"] = G5.groupby(["ab", "vq"])["x5"].agg(["count", "mean"]).unstack()
    top = R.sort_values("gain", ascending=False).head(20)
    out["top20 days: by coin/window"] = top.groupby(["coin", "win"]).agg(n=("gain", "size"), sum=("gain", "sum"), age=("age", "mean"))
    return out
