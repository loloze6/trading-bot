def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change(); sd = r1.rolling(30, min_periods=20).std()
            v = b["volume"].astype(float)
            df = pd.DataFrame({"coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "pos": np.arange(len(b)),
                "z1": r1 / sd, "rng": (h - l) / c / sd,
                "lvol": np.log(v / v.rolling(20, min_periods=10).median()),
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1, "f5": c.shift(-5) / c - 1,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "alloc": b["postRebalance_current_allocation"].astype(float)})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["day"] = d["ts"].dt.floor("D")
    for H in (1, 3, 5):
        m = d[d["pos"] % H == 0].groupby("coin")["f%d" % H].mean()
        d["x%d" % H] = d["f%d" % H] - d["coin"].map(m)
    def slope_t(x, y, day):
        m = pd.DataFrame({"x": x, "y": y, "day": day}).dropna()
        if len(m) < 30: return (np.nan, np.nan, len(m), np.nan)
        xc = m.x - m.x.mean(); b_ = (xc * (m.y - m.y.mean())).sum() / (xc**2).sum()
        e = m.y - m.y.mean() - b_ * xc
        s = (xc * e).groupby(m.day).sum()
        se = np.sqrt((s**2).sum() * len(s) / (len(s) - 1)) / (xc**2).sum()
        return (b_, b_ / se, len(m), m.day.nunique())
    out = {}
    res = {}
    for H in (1, 3, 5):
        g = d[d["fa"] & (d["pos"] % H == 0)]
        for f in ["rng", "lvol", "z1"]:
            res[f"{f} h{H}"] = slope_t(g[f], g["x%d" % H], g["day"])
        dn = g[g["z1"] < 0]
        for f in ["rng", "lvol"]:
            res[f"{f} h{H} down days"] = slope_t(dn[f], dn["x%d" % H], dn["day"])
        up = g[g["z1"] > 0]
        res[f"rng h{H} up days"] = slope_t(up["rng"], up["x%d" % H], up["day"])
        o = d[~d["fa"] & (d["pos"] % H == 0)]
        res[f"rng h{H} outside FA"] = slope_t(o["rng"], o["x%d" % H], o["day"])
        res[f"lvol h{H} outside FA"] = slope_t(o["lvol"], o["x%d" % H], o["day"])
    out["slopes (slope,t,n,days)"] = pd.DataFrame(res, index=["slope", "t", "n", "days"]).T
    g = d[d["fa"] & (d["pos"] % 3 == 0)].dropna(subset=["x3", "rng"])
    out["FA h3 excess % by rng tercile x down/up"] = g.groupby([pd.qcut(g["rng"], 3, labels=False), g["z1"] < 0])["x3"].agg(["mean", "count"]).assign(mean=lambda t: t["mean"] * 100)
    out["FA h3 excess by rng tercile, by coin"] = g.groupby([g["coin"], pd.qcut(g["rng"], 3, labels=False)])["x3"].mean().unstack() * 100
    # weekday clustered by day, FA, next-day
    fa = d[d["fa"]].dropna(subset=["x1"])
    dm = fa.groupby("day").agg(x=("x1", "mean"), ts=("ts", "first"))
    wk = dm.groupby(dm["ts"].dt.weekday)["x"].agg(["mean", "count", "std"])
    wk["t"] = wk["mean"] / (wk["std"] / np.sqrt(wk["count"]))
    out["FA next-day excess by weekday, day-clustered"] = wk
    fa2 = d[d["fa"]].dropna(subset=["x1"])
    out["FA weekday by year (mean x1 %)"] = (fa2.groupby([fa2["ts"].dt.year, fa2["ts"].dt.weekday])["x1"].mean().unstack() * 100).round(2)
    return out
