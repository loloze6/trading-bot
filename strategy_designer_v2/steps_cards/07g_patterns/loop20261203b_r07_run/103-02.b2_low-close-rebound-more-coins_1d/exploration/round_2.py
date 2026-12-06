def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=15).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "r1": r1, "z1": r1 / sd,
                "z2": (c / c.shift(2) - 1) / (sd * np.sqrt(2)),
                "loc": (h - c) / (h - l).replace(0, np.nan),
                "body": (o - c) / (h - l).replace(0, np.nan),
                "dlow": (c / l - 1) / sd,
                "fwd1": c.shift(-1) / c - 1, "fwd2": c.shift(-2) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "pos": np.arange(len(b)),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = d.groupby("coin")["fwd1"].mean(); d["ex1"] = d["fwd1"] - d["coin"].map(mu)
    mu2 = d[d.pos % 2 == 0].groupby("coin")["fwd2"].mean(); d["ex2"] = d["fwd2"] - d["coin"].map(mu2)
    d["day"] = d.ts.dt.floor("D")
    ca = d[(d.trend == "choppy") & (d.agit == "agitated")].dropna(subset=["ex1"]).copy()
    out = {}

    def dayt(x, y="ex1"):
        x = x.dropna(subset=[y])
        s = x.groupby("day")[y].sum(); n = len(x)
        m = x[y].mean()
        se = np.sqrt(((x[y] - m).groupby(x["day"]).sum() ** 2).sum()) / n
        return pd.Series({"n": n, "days": x["day"].nunique(), "mean": m, "t_day": m / se if se > 0 else np.nan})

    def slope_t(x, col, y="ex1"):
        x = x.dropna(subset=[col, y])
        X = x[col] - x[col].mean(); Y = x[y]
        b = (X * Y).sum() / (X ** 2).sum()
        e = Y - Y.mean() - b * X
        se = np.sqrt(((X * e).groupby(x["day"]).sum() ** 2).sum()) / (X ** 2).sum()
        return pd.Series({"n": len(x), "slope": b, "t_day": b / se})

    out["slope ex1 on -z1, all CA"] = slope_t(ca.assign(nz=-ca.z1), "nz").round(5)
    out["slope ex1 on loc, all CA"] = slope_t(ca, "loc").round(5)
    out["slope ex1 on loc, CA up days"] = slope_t(ca[ca.r1 > 0], "loc").round(5)
    out["slope ex1 on -z1, CA down days"] = slope_t(ca[ca.r1 < 0].assign(nz=lambda x: -x.z1), "nz").round(5)
    out["slope ex1 on -dlow, CA"] = slope_t(ca.assign(nd=-ca.dlow), "nd").round(5)
    # 2x2 z1 tercile x loc tercile
    ca["zq"] = pd.qcut(ca.z1, 3, labels=["fall", "mid", "rise"])
    ca["lq"] = pd.qcut(ca["loc"], 3, labels=["nearHigh", "mid", "nearLow"])
    g = ca.groupby(["zq", "lq"]).apply(lambda x: dayt(x)).round(4)
    out["CA ex1 by z1 tercile x loc tercile"] = g
    # deep tail grading
    bins = [-10, -2, -1.5, -1, -0.5, 0, 10]
    ca["zb"] = pd.cut(ca.z1, bins)
    out["CA ex1 by z1 bins"] = ca.groupby("zb").apply(lambda x: dayt(x)).round(4)
    # deep falls: 2-day horizon grid
    g2 = ca[ca.pos % 2 == 0].copy(); g2["zb"] = pd.cut(g2.z1, bins)
    out["CA ex2 grid by z1 bins"] = g2.groupby("zb").apply(lambda x: dayt(x, "ex2")).round(4)
    # robustness: deep falls (z1<-0.63) and nearLow loc by window group and coin
    ca["wn"] = ca.win.str[1:].astype(int)
    ca["half"] = np.where(ca.wn <= 13, "w<=13", "w>=14")
    deep = ca[ca.z1 < -0.63]
    out["deep z1 falls by window half"] = deep.groupby("half").apply(lambda x: dayt(x)).round(4)
    out["deep z1 falls by coin"] = deep.groupby("coin").apply(lambda x: dayt(x)).round(4)
    nl = ca[ca["loc"] > 0.75]; nh = ca[ca["loc"] < 0.16]
    out["loc>0.75 by half"] = nl.groupby("half").apply(lambda x: dayt(x)).round(4)
    out["loc<0.16 by half"] = nh.groupby("half").apply(lambda x: dayt(x)).round(4)
    out["loc<0.16 by coin"] = nh.groupby("coin").apply(lambda x: dayt(x)).round(4)
    # Tuesday check by half
    ca["wd"] = ca.ts.dt.weekday
    out["Tuesday by half"] = ca[ca.wd == 1].groupby("half").apply(lambda x: dayt(x)).round(4)
    # book: in position vs deep falls
    out["deep falls held share"] = f"{(deep.alloc > 0).mean():.3f} of {len(deep)}"
    return out
