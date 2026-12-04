def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            d = pd.DataFrame()
            d["nxt"] = c.shift(-1) / c - 1
            d["r1"] = c / c.shift(1) - 1
            d["gap"] = o / c.shift(1) - 1
            d["body"] = (c - o) / o
            rng = (h - l)
            d["cl"] = (c - l) / rng.replace(0, np.nan)
            d["relr"] = rng / c
            d["vol20"] = d["r1"].rolling(20, min_periods=15).std().shift(1)
            d["z1"] = d["r1"] / d["vol20"]
            d["r2prev"] = c.shift(1) / c.shift(3) - 1
            d["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d["reg"] = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            d["coin"] = coin; d["win"] = w
            d["wn"] = int(str(w).lstrip("w"))
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    mu = D.groupby("coin")["nxt"].mean()
    D["ex"] = D["nxt"] - D["coin"].map(mu)
    D = D.dropna(subset=["ex"])
    CA = D[D["reg"] == "choppy agitated"].copy()
    out = {}
    def ct(x):
        g = x.groupby("day")["ex"].apply(lambda s: (s - x["ex"].mean()).sum())
        G = len(g)
        se = np.sqrt((g**2).sum() * G / max(G-1, 1)) / len(x)
        return pd.Series({"n": len(x), "days": G, "mean": x["ex"].mean(), "t_day": x["ex"].mean() / se if se > 0 else np.nan})
    # double sort r1 tercile x cl tercile
    x = CA.dropna(subset=["cl", "r1"]).copy()
    x["r1t"] = pd.qcut(x["r1"], 3, labels=["fall", "flat", "rise"])
    x["clt"] = pd.qcut(x["cl"], 3, labels=["lowc", "midc", "highc"])
    out["r1 x cl"] = x.groupby(["r1t", "clt"], observed=True).apply(ct)
    # z1 (fall in own vol units) quintiles, day-clustered
    y = CA.dropna(subset=["z1"]).copy()
    y["q"] = pd.qcut(y["z1"], 5, labels=[f"q{i}" for i in range(1, 6)])
    t = y.groupby("q", observed=True).apply(ct); t["lo"] = y.groupby("q", observed=True)["z1"].min().values
    out["CA by z1 (fall in vol units)"] = t
    # OLS joint standardized
    z = CA.dropna(subset=["cl", "z1", "gap", "body", "relr"]).copy()
    X = z[["cl", "z1", "gap", "body", "relr"]]
    X = (X - X.mean()) / X.std()
    X.insert(0, "const", 1.0)
    beta, *_ = np.linalg.lstsq(X.values, z["ex"].values, rcond=None)
    res = z["ex"].values - X.values @ beta
    XtX_inv = np.linalg.inv(X.values.T @ X.values)
    # day-clustered se
    S = np.zeros((X.shape[1], X.shape[1]))
    for _, idx in z.groupby("day").indices.items():
        s = X.values[idx].T @ res[idx]; S += np.outer(s, s)
    se = np.sqrt(np.diag(XtX_inv @ S @ XtX_inv))
    out["CA joint OLS (std units)"] = pd.DataFrame({"beta": beta, "t_day": beta / se}, index=X.columns)
    # z1 bottom quintile vs rest, by window half and by coin
    y["bigfall"] = y["q"] == "q1"
    y["half"] = np.where(y["wn"] <= 12, "w1-w12", "w13-w18")
    out["bigfall by half"] = y.groupby(["half", "bigfall"]).apply(ct)
    out["bigfall by coin"] = y[y["bigfall"]].groupby("coin").apply(ct)
    # same z1 sort in other regimes (comparison)
    o = D.dropna(subset=["z1"]).copy()
    o["q"] = o.groupby("reg")["z1"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["z1 q1 vs q5 by regime"] = o[o["q"].isin([0, 4])].groupby(["reg", "q"]).apply(ct)
    # gap down vs intraday fall
    g = CA.dropna(subset=["gap", "body"]).copy()
    g["gq"] = pd.qcut(g["gap"].rank(method="first"), 3, labels=["gapdn", "gap0", "gapup"])
    g["bq"] = pd.qcut(g["body"], 3, labels=["red", "flat", "green"])
    out["gap x body"] = g.groupby(["gq", "bq"], observed=True).apply(ct)
    return out
