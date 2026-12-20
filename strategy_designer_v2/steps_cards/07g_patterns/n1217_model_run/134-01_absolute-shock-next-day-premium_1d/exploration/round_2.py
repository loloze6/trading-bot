def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "z": r / s20.shift(1),
                "n1": c.shift(-1) / c - 1,
                "n2": c.shift(-2) / c - 1,
                "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                "clpos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "rngz": ((b["high"] - b["low"]) / c) / (((b["high"] - b["low"]) / c).rolling(20, min_periods=10).mean().shift(1)),
                "vol": b["volume"].astype(float),
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
            })
            df["volz"] = df["vol"] / df["vol"].rolling(20, min_periods=10).mean().shift(1)
            df["idx"] = np.arange(len(df))
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    D["x1"] = D["n1"] - D["coin"].map(D.groupby("coin")["n1"].mean())
    g2 = D[D["idx"] % 2 == 0]
    D["x2"] = D["n2"] - D["coin"].map(g2.groupby("coin")["n2"].mean())
    D["day"] = D["ts"].dt.floor("D")
    D["reg"] = D["trend"] + " " + D["agit"]

    def dayt(s, col):
        s = s.dropna(subset=[col])
        if len(s) < 10:
            return pd.Series({"n": len(s), "days": np.nan, "mean%": np.nan, "t_day": np.nan})
        m = s[col].mean()
        dev = (s[col] - m).groupby(s["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(s)
        return pd.Series({"n": len(s), "days": s["day"].nunique(), "mean%": 100 * m, "t_day": m / se})

    def slope(s, xcol, ycol):
        s = s.dropna(subset=[xcol, ycol])
        if len(s) < 30:
            return pd.Series({"n": len(s), "slope": np.nan, "t_day": np.nan})
        x = s[xcol] - s[xcol].mean(); y = s[ycol] - s[ycol].mean()
        b = (x * y).sum() / (x * x).sum()
        e = y - b * x
        sc = (x * e).groupby(s["day"]).sum()
        se = np.sqrt((sc ** 2).sum()) / (x * x).sum()
        return pd.Series({"n": len(s), "days": s["day"].nunique(), "slope": b, "t_day": b / se})

    out = {}
    # 1. close location on wide days: signed close position (2*clpos-1) graded with range size
    D["clsig"] = 2 * D["clpos"] - 1
    D["clw"] = D["clsig"] * D["rngz"]
    out["slope x1 on close-loc x range (all)"] = slope(D, "clw", "x1")
    out["slope x1 on close-loc (all)"] = slope(D, "clsig", "x1")
    out["slope x1 on z (signed, all)"] = slope(D, "z", "x1")
    D["absz"] = D["z"].abs()
    out["slope x1 on |z| by regime"] = D.groupby("reg").apply(lambda s: slope(s, "absz", "x1"))
    out["slope x1 on signed z by regime"] = D.groupby("reg").apply(lambda s: slope(s, "z", "x1"))
    # up shocks: next day by regime (rest of earlier table)
    up = D[D["z"] >= 1.5]; dn = D[D["z"] <= -1.5]
    out["z>=1.5 next1 by regime"] = up.groupby("reg").apply(lambda s: dayt(s, "x1"))
    out["z<=-1.5 next1 by regime"] = dn.groupby("reg").apply(lambda s: dayt(s, "x1"))
    # down shock close near low, graded: slope of x1 on (1-clpos)*|z| among down days
    dd = D[D["z"] < 0].copy(); dd["lowclose_shock"] = (1 - dd["clpos"]) * dd["absz"]
    out["down days: slope x1 on lowclose*|z|"] = slope(dd, "lowclose_shock", "x1")
    out["down days: slope x1 on lowclose*|z| by year"] = dd.groupby("yr").apply(lambda s: slope(s, "lowclose_shock", "x1"))
    out["down days: slope x2 (grid) on lowclose*|z|"] = slope(dd[dd["idx"] % 2 == 0], "lowclose_shock", "x2")
    # volume shock graded
    D["lvz"] = np.log(D["volz"].replace(0, np.nan))
    out["slope x1 on log volume surprise x sign(r)"] = slope(D.assign(v=D["lvz"] * np.sign(D["r"])), "v", "x1")
    out["slope x1 on log volume surprise"] = slope(D, "lvz", "x1")
    # small up days fade
    sm = D[(D["z"] > 0) & (D["z"] < 1)]
    out["small up days next1 by year"] = sm.groupby("yr").apply(lambda s: dayt(s, "x1"))
    return out
