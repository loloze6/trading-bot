def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in (10, 20):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "fc": b["forecast"],
                "ret20": c / c.shift(20) - 1,
            })
            for L in (10, 20, 40, 60):
                f[f"sw{L}"] = r.rolling(L).std()
            # own-history relative swing: sw20 over its mean of the previous ~120 bars available in window
            f["sw20rel"] = f["sw20"] / f["sw20"].rolling(120, min_periods=60).mean()
            f["sw20_60"] = f["sw20"] / f["sw60"]
            for h in (10, 20):
                f[f"fwd{h}"] = c.shift(-h) / c - 1 - drift[h]
            f["yr"] = f["day"].dt.year
            rows.append(f)
    d = pd.concat(rows)
    rc = d[d.rc].copy()
    # within-coin demeaned swing (coin's mean in regime)
    for L in (10, 20, 40, 60):
        rc[f"sw{L}dm"] = rc[f"sw{L}"] - rc.groupby("coin")[f"sw{L}"].transform("mean")
        rc[f"sw{L}z"] = rc[f"sw{L}"] / rc.groupby("coin")[f"sw{L}"].transform("mean")
    out = {}

    def slope(df, x, y):
        df = df[[x, y, "day"]].dropna()
        if len(df) < 10:
            return pd.Series({"n": len(df)})
        s = stats.linregress(df[x], df[y])
        return pd.Series({"n": len(df), "slope": s.slope, "t": s.slope / s.stderr,
                          "days": df["day"].nunique()})

    res = {}
    for h in (10, 20):
        g = rc[rc.pos % h == 0]
        for x in ("sw10", "sw20", "sw40", "sw60", "sw10z", "sw20z", "sw40z", "sw60z",
                  "sw20rel", "sw20_60"):
            res[f"h{h} {x}"] = slope(g, x, f"fwd{h}")
    out["slopes"] = pd.DataFrame(res).T
    # within coin, by coin, h10 grid, sw20z
    g10 = rc[rc.pos % 10 == 0]
    out["sw20z by coin h10"] = g10.groupby("coin").apply(lambda z: slope(z, "sw20z", "fwd10"))
    out["sw20z by year h10"] = g10.groupby("yr").apply(lambda z: slope(z, "sw20z", "fwd10"))
    # halves of within-coin relative swing h10 and h20
    for h in (10, 20):
        g = rc[rc.pos % h == 0].dropna(subset=["sw20z", f"fwd{h}"])
        q = pd.qcut(g["sw20z"], 3)
        out[f"terciles sw20z h{h}"] = g.groupby(q, observed=True)[f"fwd{h}"].agg(
            ["count", "mean", "median"])
    # day-clustered t for sw20z at h20
    g = rc[rc.pos % 20 == 0].dropna(subset=["sw20z", "fwd20"])
    x = g.sw20z - g.sw20z.mean()
    beta = (x * g.fwd20).sum() / (x ** 2).sum()
    e = g.fwd20 - g.fwd20.mean() - beta * x
    sc = (x * e).groupby(g.day).sum()
    se = np.sqrt((sc ** 2).sum()) / (x ** 2).sum()
    out["h20 sw20z day-clustered"] = pd.Series({"beta": beta, "t": beta / se, "days": g.day.nunique()})
    # active-day book on low vs high relative swing
    return out
