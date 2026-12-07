def explore(data):
    import numpy as np, pandas as pd
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            if len(c) > 1:
                rets.append(pd.Series(c[1:] / c[:-1] - 1))
        drift[coin] = pd.concat(rets).mean() if rets else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=20).std()
            cl = (c - l) / (h - l).replace(0, np.nan)
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "r1": r1, "sd": sd, "z": r1 / sd, "cl": cl,
                "r5": c / c.shift(5) - 1,
                "fc": b["forecast"].astype(float),
                "tr": b["regime_trend"].astype(str), "ag": b["regime_agitation"].astype(str),
            })
            d["z5"] = d["r5"] / (sd * np.sqrt(5))
            for k in (1, 2, 3, 5):
                d[f"f{k}"] = c.shift(-k) / c - 1 - drift[coin] * k
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    df["day"] = df["ts"].dt.floor("D")
    df["fall"] = -df["z"]
    df["fall5"] = -df["z5"]
    df["negcl"] = -df["cl"]
    fa = (df["tr"] == "falling") & (df["ag"] == "agitated")
    sit = (df["r1"] < 0) & (df["cl"] < 0.5)

    def clus(sub, x, y):
        s = sub.dropna(subset=[x, y])
        if len(s) < 20:
            return (np.nan, np.nan, len(s), 0)
        X = s[x].values; Y = s[y].values
        Xc = X - X.mean()
        bb = (Xc * (Y - Y.mean())).sum() / (Xc ** 2).sum()
        a = Y.mean() - bb * X.mean()
        e = Y - a - bb * X
        sc = pd.Series(Xc * e).groupby(s["day"].values).sum()
        se = np.sqrt((sc ** 2).sum()) / (Xc ** 2).sum()
        return (bb, bb / se, len(s), s["day"].nunique())

    def meant(sub, y):
        s = sub.dropna(subset=[y])
        g = s.groupby("day")[y].sum()
        n = s.groupby("day")[y].size()
        m = s[y].mean()
        dev = (s[y] - m).groupby(s["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(s) if len(s) > 1 else np.nan
        return m, m / se if se else np.nan, len(s), s["day"].nunique()

    out = {}
    res = []
    sets = [("FA sit", fa & sit), ("FA sit fc>0", fa & sit & (df["fc"] > 0)),
            ("nonFA sit", (~fa) & sit & (df["tr"] != "unknown")),
            ("FA all down", fa & (df["r1"] < 0)), ("FA all", fa)]
    for name, m in sets:
        for k in (1, 2, 3, 5):
            sub = df[m]
            if k > 1:
                sub = sub[sub["pos"] % k == 0]
            bb, t, n, nd = clus(sub, "fall", f"f{k}")
            mm, mt, _, _ = meant(sub, f"f{k}")
            res.append([name, k, bb, t, n, nd, mm, mt])
    out["slope fall->fwd and mean"] = pd.DataFrame(res, columns=["set", "h", "slope", "t", "n", "days", "mean_ex", "mean_t"])

    s = df[fa & sit].copy()
    s["q"] = pd.qcut(s["fall"], 4, labels=["q1", "q2", "q3", "q4"])
    out["FA sit by fall quartile"] = s.groupby("q", observed=True).agg(
        f1=("f1", "mean"), f2=("f2", "mean"), f3=("f3", "mean"), n=("f1", "count"), fall=("fall", "mean"))
    s["lq"] = pd.cut(s["cl"], [0, 0.1, 0.25, 0.5], include_lowest=True)
    out["FA sit by close loc"] = s.groupby("lq", observed=True).agg(
        f1=("f1", "mean"), f2=("f2", "mean"), n=("f1", "count"))
    a = df[fa & (df["r1"] < 0)].copy()
    a["lq"] = pd.cut(a["cl"], [0, 0.1, 0.25, 0.5, 0.75, 1.0], include_lowest=True)
    out["FA down by close loc"] = a.groupby("lq", observed=True).agg(f1=("f1", "mean"), f2=("f2", "mean"), n=("f1", "count"))
    a5 = df[fa].copy()
    a5["q5"] = pd.qcut(a5["fall5"], 5, labels=False, duplicates="drop")
    out["FA all by 5d fall quintile"] = a5.groupby("q5").agg(f1=("f1", "mean"), f3=("f3", "mean"), n=("f1", "count"), fall5=("fall5", "mean"))

    res = []
    for g, sub in s.groupby("coin"):
        bb, t, n, nd = clus(sub, "fall", "f1")
        res.append([g, bb, t, n, sub["f1"].mean()])
    out["FA sit by coin"] = pd.DataFrame(res, columns=["coin", "slope", "t", "n", "mean_f1"])
    out["FA sit by window"] = s.groupby("win").agg(n=("f1", "count"), mean_f1=("f1", "mean"), mean_fall=("fall", "mean"))
    res = []
    for g, sub in s.groupby(s["ts"].dt.year):
        bb, t, n, nd = clus(sub, "fall", "f1")
        res.append([g, bb, t, n, sub["f1"].mean()])
    out["FA sit by year"] = pd.DataFrame(res, columns=["year", "slope", "t", "n", "mean_f1"])

    res = []
    for name, sub, x in [("FA sit negcl", s, "negcl"), ("FA down negcl", a, "negcl"),
                         ("FA all negcl", df[fa], "negcl"), ("nonFA all negcl", df[(~fa) & (df["tr"] != "unknown")], "negcl"),
                         ("FA all fall5", df[fa], "fall5"), ("FA all fall", df[fa], "fall")]:
        for k in (1, 3):
            ss = sub if k == 1 else sub[sub["pos"] % k == 0]
            bb, t, n, nd = clus(ss, x, f"f{k}")
            res.append([name, k, bb, t, n, nd])
    out["other predictors"] = pd.DataFrame(res, columns=["set", "h", "slope", "t", "n", "days"])
    return out
