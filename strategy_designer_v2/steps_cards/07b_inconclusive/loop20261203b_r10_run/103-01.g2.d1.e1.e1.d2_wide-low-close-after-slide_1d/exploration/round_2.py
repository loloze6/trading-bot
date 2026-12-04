def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allret = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values
            n = len(b)
            base = pd.Series(hi - lo).shift(1).rolling(20).mean().values
            for i in range(0, n - 2, 2):
                allret.append((coin, c[i + 2] / c[i] - 1))
            for i in range(0, n, 2):
                if i < 10 or i + 2 >= n or np.isnan(base[i]) or base[i] <= 0:
                    continue
                if not (b["regime_trend"].iat[i] == "choppy" and b["regime_agitation"].iat[i] == "calm"):
                    continue
                rows.append({"coin": coin, "win": w, "year": pd.Timestamp(b["timestamp"].iat[i]).year,
                             "r10": c[i] / c[i - 10] - 1, "sig": (hi[i] - c[i]) / base[i],
                             "width": (hi[i] - lo[i]) / base[i],
                             "r2": c[i + 2] / c[i] - 1, "day": str(b["timestamp"].iat[i])[:10]})
    df = pd.DataFrame(rows)
    t = pd.DataFrame(allret, columns=["coin", "r"])
    df["x2"] = df["r2"] - df["coin"].map(t.groupby("coin")["r"].mean())
    out = {}

    def clus(sub):
        if len(sub) < 10:
            return {"n": len(sub), "days": sub["day"].nunique(), "slope": np.nan, "t_cl": np.nan, "wmean": np.nan}
        X = np.column_stack([np.ones(len(sub)), sub["sig"].values]); y = sub["x2"].values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        g = pd.DataFrame(X * e[:, None]).groupby(sub["day"].values).sum().values
        G = len(g); k = 2; N = len(y)
        V = XtX @ (g.T @ g) @ XtX * G / (G - 1) * (N - 1) / (N - k)
        w = sub["sig"].values
        return {"n": N, "days": G, "slope": beta[1], "t_cl": beta[1] / np.sqrt(V[1, 1]),
                "wmean": (w * y).sum() / w.sum() if w.sum() > 0 else np.nan}

    res = []
    for name, sub in [("all", df), ("fall10", df[df.r10 < 0]), ("rise10", df[df.r10 >= 0])]:
        d = clus(sub.reset_index(drop=True)); d["set"] = name; res.append(d)
    out["clustered"] = pd.DataFrame(res)
    out["all_by_coin"] = pd.DataFrame([dict(clus(s.reset_index(drop=True)), coin=k) for k, s in df.groupby("coin")])
    out["all_by_year"] = pd.DataFrame([dict(clus(s.reset_index(drop=True)), year=k) for k, s in df.groupby("year")])
    a = df.copy()
    a["sq"] = pd.qcut(a["sig"], 4, labels=False, duplicates="drop")
    out["all_by_sig_q"] = a.groupby("sq").agg(x2=("x2", "mean"), r2=("r2", "mean"), n=("x2", "count"), sig=("sig", "mean"))
    return out
