def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allr.append((c.shift(-1) / c - 1).dropna())
        mu = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l).replace(0, np.nan)
            loc = (c - l) / rng  # 0 at low, 1 at high
            r1 = c.shift(-1) / c - 1
            r3 = c.shift(-3) / c - 1
            prior = c / c.shift(1) - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "day": ts.dt.floor("D"), "year": ts.dt.year,
                               "loc": loc, "r1": r1, "ex1": r1 - mu, "r3": r3, "ex3": r3 - 3 * mu,
                               "prior": prior, "range": rng / c,
                               "fc": b["forecast"].astype(float),
                               "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str),
                               "pos": np.arange(len(b))})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True).dropna(subset=["loc", "ex1"])

    def pooled(x, col="ex1"):
        x = x.dropna(subset=[col])
        if len(x) < 5: return (len(x), np.nan, np.nan)
        m = x[col].mean()
        dev = (x[col] - m).groupby(x["day"]).sum()
        D = len(dev)
        se = np.sqrt((dev ** 2).sum() * D / max(D - 1, 1)) / len(x)
        return (len(x), m, m / se if se > 0 else np.nan)

    out = {}
    d["locbin"] = pd.cut(d["loc"], [-0.01, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.01])
    ca = d[d["reg"] == "choppy_agitated"]
    t = []
    for k, g in ca.groupby("locbin", observed=True):
        n, m, tt = pooled(g); t.append([str(k), n, m * 100, tt])
    out["CA: loc bin -> next-day excess %"] = pd.DataFrame(t, columns=["bin", "n", "mean%", "t"])
    t = []
    for k, g in d[d["loc"] < 0.5].groupby("reg"):
        n, m, tt = pooled(g); n2, m2, t2 = pooled(g[g["loc"] < 0.2])
        t.append([k, n, m * 100, tt, n2, m2 * 100, t2])
    out["low half by regime (all, and loc<0.2)"] = pd.DataFrame(t, columns=["reg", "n", "mean%", "t", "n<.2", "mean<.2%", "t<.2"])
    low = ca[ca["loc"] < 0.5]
    t = []
    for k, g in low.groupby("coin"):
        n, m, tt = pooled(g); t.append([k, n, m * 100, tt])
    out["CA low half by coin"] = pd.DataFrame(t, columns=["coin", "n", "mean%", "t"])
    t = []
    for k, g in low.groupby("year"):
        n, m, tt = pooled(g); t.append([k, n, m * 100, tt])
    out["CA low half by year"] = pd.DataFrame(t, columns=["year", "n", "mean%", "t"])
    t = []
    low = low.copy()
    low["pbin"] = pd.qcut(low["prior"], 3, labels=["down day", "mid", "up day"])
    low["rbin"] = pd.qcut(low["range"], 3, labels=["narrow", "mid", "wide"])
    for col in ["pbin", "rbin"]:
        for k, g in low.groupby(col, observed=True):
            n, m, tt = pooled(g); t.append([col, str(k), n, m * 100, tt])
    out["CA low half by prior day return / range"] = pd.DataFrame(t, columns=["by", "grp", "n", "mean%", "t"])
    # 3-day horizon, grid
    g3 = ca[(ca["pos"] % 3 == 0)]
    t = []
    for k, g in g3.groupby("locbin", observed=True):
        n, m, tt = pooled(g, "ex3"); t.append([str(k), n, m * 100, tt])
    out["CA 3-day grid excess by loc bin"] = pd.DataFrame(t, columns=["bin", "n", "mean%", "t"])
    # correlation grading within low half
    out["CA low half spearman loc vs ex1"] = str(stats.spearmanr(low["loc"], low["ex1"]))
    out["CA all spearman loc vs ex1"] = str(stats.spearmanr(ca["loc"], ca["ex1"]))
    return out
