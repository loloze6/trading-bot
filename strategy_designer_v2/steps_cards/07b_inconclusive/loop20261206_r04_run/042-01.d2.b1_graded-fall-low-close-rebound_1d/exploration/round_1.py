def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            rets.append(pd.Series(c[1:]/c[:-1]-1))
        drift[coin] = pd.concat(rets).mean() if rets else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=20).std()
            loc = (c - l) / (h - l).replace(0, np.nan)
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "r1": r1, "sd": sd, "z": r1 / sd, "loc": loc,
                "fc": b["forecast"].astype(float),
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
            })
            for k in (1, 2, 3, 5):
                d[f"f{k}"] = c.shift(-k) / c - 1 - drift[coin] * k
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    df["day"] = df["ts"].dt.floor("D")
    fa = (df.tr == "falling") & (df.ag == "agitated")
    sit = (df.r1 < 0) & (df.loc < 0.5)
    df["fall"] = -df["z"]

    def clus(sub, x, y):
        s = sub.dropna(subset=[x, y])
        if len(s) < 20: return (np.nan, np.nan, len(s), 0)
        X = s[x].values; Y = s[y].values
        Xc = X - X.mean()
        b = (Xc * (Y - Y.mean())).sum() / (Xc**2).sum()
        a = Y.mean() - b * X.mean()
        e = Y - a - b * X
        sc = pd.Series(Xc * e).groupby(s["day"].values).sum()
        se = np.sqrt((sc**2).sum()) / (Xc**2).sum()
        return (b, b / se, len(s), s["day"].nunique())

    out = {}
    res = []
    for name, m in [("FA sit", fa & sit), ("FA sit fc>0", fa & sit & (df.fc > 0)),
                    ("nonFA sit", (~fa) & sit & df.tr.ne("unknown")), ("FA all down", fa & (df.r1 < 0))]:
        for k in (1, 2, 3, 5):
            sub = df[m]
            if k > 1: sub = sub[sub.pos % k == 0]
            b, t, n, nd = clus(sub, "fall", f"f{k}")
            res.append([name, k, b, t, n, nd, sub[f"f{k}"].mean()])
    out["slope fall->fwd"] = pd.DataFrame(res, columns=["set", "h", "slope", "t", "n", "days", "mean_ex"])

    s = df[fa & sit].copy()
    s["q"] = pd.qcut(s["fall"], 4, labels=["q1", "q2", "q3", "q4"])
    out["FA sit by fall quartile"] = s.groupby("q")[["f1", "f2", "fall"]].agg(["mean", "count"])
    s["lq"] = pd.cut(s["loc"], [0, 0.1, 0.25, 0.5], include_lowest=True)
    out["FA sit by loc"] = s.groupby("lq")[["f1", "f2"]].agg(["mean", "count"])
    # by coin and window
    res = []
    for g, sub in s.groupby("coin"):
        b, t, n, nd = clus(sub, "fall", "f1"); res.append([g, b, t, n, sub.f1.mean()])
    out["by coin"] = pd.DataFrame(res, columns=["coin", "slope", "t", "n", "mean_f1"])
    res = []
    for g, sub in s.groupby("win"):
        res.append([g, len(sub), sub.f1.mean(), sub.fall.mean()])
    out["by window"] = pd.DataFrame(res, columns=["win", "n", "mean_f1", "mean_fall"])
    res = []
    for g, sub in s.groupby(s.ts.dt.year):
        b, t, n, nd = clus(sub, "fall", "f1"); res.append([g, b, t, n, sub.f1.mean()])
    out["by year"] = pd.DataFrame(res, columns=["year", "slope", "t", "n", "mean_f1"])
    # loc as predictor
    b, t, n, nd = clus(s.assign(neg_loc=-s["loc"]), "neg_loc", "f1")
    out["FA sit: -loc slope f1"] = f"slope {b:.5f} t {t:.2f} n {n}"
    a = df[fa & (df.r1 < 0)].assign(neg_loc=lambda x: -x["loc"])
    b, t, n, nd = clus(a, "neg_loc", "f1")
    out["FA down: -loc slope f1"] = f"slope {b:.5f} t {t:.2f} n {n}"
    return out
