def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allr.append((c.shift(-1) / c - 1).dropna())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l).replace(0, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({"coin": coin, "win": w, "day": ts.dt.floor("D"),
                "loc": (c - l) / rng, "range": rng / c, "fromhigh": (h - c) / c,
                "ex1": c.shift(-1) / c - 1 - mu, "ex2": c.shift(-2) / c - 1 - 2 * mu,
                "pos": np.arange(len(b)), "fc": b["forecast"].astype(float),
                "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)}))
    d = pd.concat(rows, ignore_index=True).dropna(subset=["loc", "ex1"])

    def pooled(x, col="ex1"):
        x = x.dropna(subset=[col])
        if len(x) < 5: return (len(x), np.nan, np.nan)
        m = x[col].mean()
        dev = (x[col] - m).groupby(x["day"]).sum()
        D = len(dev)
        se = np.sqrt((dev ** 2).sum() * D / max(D - 1, 1)) / len(x)
        return (len(x), m * 100, m / se if se > 0 else np.nan)

    out = {}
    ca = d[d["reg"] == "choppy_agitated"].copy()
    out["CA: forecast>0 vs loc<0.5 crosstab"] = pd.crosstab(ca["fc"] > 0, ca["loc"] < 0.5)
    t = []
    for name, g in [("fc>0", ca[ca.fc > 0]), ("fc>0 & loc>=.5", ca[(ca.fc > 0) & (ca["loc"] >= 0.5)]),
                    ("loc<.5", ca[ca["loc"] < 0.5])]:
        t.append([name, *pooled(g)])
    out["CA case definitions"] = pd.DataFrame(t, columns=["set", "n", "mean%", "t"])
    # fall from the day's high into the close, graded
    ca["fhq"] = pd.qcut(ca["fromhigh"], 5, labels=False)
    t = []
    for k, g in ca.groupby("fhq"):
        t.append([k, g["fromhigh"].mean() * 100, *pooled(g), *pooled(g, "ex2")[1:]])
    out["CA fromhigh quintile -> ex1, ex2"] = pd.DataFrame(t, columns=["q", "fromhigh%", "n", "mean1%", "t1", "mean2%", "t2"])
    out["CA spearman fromhigh vs ex1"] = str(stats.spearmanr(ca["fromhigh"], ca["ex1"], nan_policy="omit"))
    # fromhigh in other regimes (top quintile within each regime)
    t = []
    for k, g in d.groupby("reg"):
        q = g["fromhigh"].quantile(0.8)
        t.append([k, *pooled(g[g["fromhigh"] >= q]), stats.spearmanr(g["fromhigh"], g["ex1"]).statistic])
    out["top-quintile fromhigh by regime"] = pd.DataFrame(t, columns=["reg", "n", "mean%", "t", "spearman"])
    # low half x range
    low = ca[ca["loc"] < 0.5].copy()
    low["rb"] = pd.qcut(low["range"], 2, labels=["narrow", "wide"])
    low["lb"] = pd.cut(low["loc"], [-0.01, 0.25, 0.5], labels=["deep", "shallow"])
    t = []
    for (a, b2), g in low.groupby(["rb", "lb"], observed=True):
        t.append([a, b2, *pooled(g)])
    out["CA low half range x depth"] = pd.DataFrame(t, columns=["range", "depth", "n", "mean%", "t"])
    # top fromhigh tercile by coin and by window-group
    top = ca[ca["fromhigh"] >= ca["fromhigh"].quantile(2 / 3)]
    t = []
    for k, g in top.groupby("coin"):
        t.append([k, *pooled(g)])
    out["CA top-third fromhigh by coin"] = pd.DataFrame(t, columns=["coin", "n", "mean%", "t"])
    t = []
    for k, g in top.groupby("win"):
        t.append([k, *pooled(g)])
    out["CA top-third fromhigh by window"] = pd.DataFrame(t, columns=["win", "n", "mean%", "t"])
    return out
