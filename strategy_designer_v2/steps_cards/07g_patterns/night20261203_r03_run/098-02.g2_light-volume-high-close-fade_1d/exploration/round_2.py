def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allret = {1: [], 2: [], 3: []}
        frames = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True).copy()
            c = b["close"]; o = b["open"]; h = b["high"]; l = b["low"]; v = b["volume"]
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=10).std()
            rng = (h - l).replace(0, np.nan)
            b["loc"] = (c - l) / rng
            b["volr"] = np.log(v / v.shift(1).rolling(20, min_periods=10).mean())
            b["r1z"] = r1 / sd
            b["range_z"] = np.log(((h - l) / c) / ((h - l) / c).shift(1).rolling(20, min_periods=10).mean())
            b["upwick"] = (h - np.maximum(o, c)) / rng
            b["body"] = (c - o) / rng
            b["locXr1z"] = b["loc"].clip(0, 1) * b["r1z"].clip(lower=0)
            b["locXvol"] = b["loc"] * (-b["volr"])
            b["win"] = w; b["coin"] = coin
            b["pos"] = np.arange(len(b))
            for H in (1, 2, 3):
                fr = c.shift(-H) / c - 1
                b[f"f{H}"] = fr
                allret[H].append(fr[b["pos"] % H == 0].dropna())
            frames.append(b)
        bb = pd.concat(frames)
        for H in (1, 2, 3):
            m = pd.concat(allret[H]).mean()
            bb[f"x{H}"] = -(bb[f"f{H}"] - m)
        rows.append(bb)
    d = pd.concat(rows)
    d["day"] = pd.to_datetime(d["timestamp"]).dt.floor("D")
    d["year"] = pd.to_datetime(d["timestamp"]).dt.year
    rc = d[(d.regime_trend == "rising") & (d.regime_agitation == "calm")]
    out = {}

    def slope(feat, H):
        s = rc[rc.pos % H == 0].dropna(subset=[feat, f"x{H}"])
        x = s[feat] - s[feat].mean(); y = s[f"x{H}"]
        b1 = (x * y).sum() / (x * x).sum()
        e = (y - y.mean() - b1 * x)
        sc = (x * e).groupby(s["day"]).sum()
        se = np.sqrt((sc ** 2).sum()) / (x * x).sum()
        rho, p = stats.spearmanr(s[feat], y)
        return {"feat": feat, "H": H, "n": len(s), "days": s.day.nunique(),
                "slope": b1, "t_day": b1 / se, "spearman": rho, "p": p}

    res = []
    for H in (1, 2, 3):
        for f in ["loc", "volr", "r1z", "range_z", "upwick", "body", "locXr1z", "locXvol"]:
            res.append(slope(f, H))
    out["slopes (positive = predicts fall)"] = pd.DataFrame(res).round(4)

    # consistency of the strongest-looking angles by year
    s = rc[rc.pos % 2 == 0].dropna(subset=["x2", "loc", "upwick", "range_z", "volr"])
    s = s.copy()
    s["hiclose"] = s["loc"] >= s["loc"].median()
    s["bigwick"] = s["upwick"] >= s["upwick"].quantile(0.8)
    s["wide"] = s["range_z"] >= s["range_z"].quantile(0.8)
    out["hiclose by year"] = s.groupby(["year", "hiclose"])["x2"].agg(["count", "mean"]).round(4).unstack()
    out["bigwick by year"] = s.groupby(["year", "bigwick"])["x2"].agg(["count", "mean"]).round(4).unstack()
    out["wide by year"] = s.groupby(["year", "wide"])["x2"].agg(["count", "mean"]).round(4).unstack()

    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; tr.append(t)
    if tr:
        T = pd.concat(tr)
        T["fq"] = pd.qcut(T["entry_forecast"].abs(), 3, labels=False, duplicates="drop")
        out["trades by |entry forecast| tercile"] = T.groupby("fq")[["profit_loss_percent", "net_profit_loss_percent"]].agg(["count", "mean"]).round(3)
        out["trades by coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean"]).round(3)
    return out
