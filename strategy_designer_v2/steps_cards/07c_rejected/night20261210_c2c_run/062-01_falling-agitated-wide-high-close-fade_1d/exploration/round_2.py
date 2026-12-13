def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            rng = b["high"] - b["low"]
            mr = rng.rolling(20, min_periods=20).mean()
            c = b["close"]
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": b["timestamp"].astype(str),
                "clv": (c - b["low"]) / rng.replace(0, np.nan),
                "ratio": rng / mr,
                "prod": (c - b["low"]) / mr,
                "ret1d": c.pct_change(), "ret5d": c / c.shift(5) - 1,
                "ret20d": c / c.shift(20) - 1,
                "r1": c.shift(-1) / c - 1, "r2": c.shift(-2) / c - 1,
                "r3": c.shift(-3) / c - 1, "r5": c.shift(-5) / c - 1,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
            })
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    for h in [1, 2, 3, 5]:
        g = df[df["pos"] % h == 0]
        dr = g.groupby("coin")[f"r{h}"].mean()
        df[f"x{h}"] = df[f"r{h}"] - df["coin"].map(dr)
    fa = df[df["fa"] & df["prod"].notna()].copy()

    def dayt(g, col):
        s = g[["ts", col]].dropna()
        if len(s) < 3:
            return pd.Series({"n": len(s), "days": s["ts"].nunique(), "mean%": np.nan, "t_day": np.nan})
        m = s[col].mean()
        dev = (s[col] - m).groupby(s["ts"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(s)
        return pd.Series({"n": len(s), "days": s["ts"].nunique(), "mean%": m * 100, "t_day": m / se})

    out = {}
    hz = []
    for h in [1, 2, 3, 5]:
        g = fa[fa["pos"] % h == 0]
        r = dayt(g, f"x{h}"); r["h"] = h; hz.append(r)
    out["all FA bars excess by horizon"] = pd.DataFrame(hz)
    out["all FA x1 by window"] = fa.groupby("win").apply(lambda g: dayt(g, "x1"))
    fa["r5q"] = pd.qcut(fa["ret5d"].rank(method="first"), 5, labels=False)
    out["x1 by prior 5d return quintile"] = fa.groupby("r5q").apply(lambda g: dayt(g, "x1"))
    g3 = fa[fa["pos"] % 3 == 0]
    out["x3 by prior 5d return quintile"] = g3.groupby("r5q").apply(lambda g: dayt(g, "x3"))
    fa["r20q"] = pd.qcut(fa["ret20d"].rank(method="first"), 5, labels=False)
    out["x1 by prior 20d return quintile"] = fa.groupby("r20q").apply(lambda g: dayt(g, "x1"))
    out["x3 by prior 20d return quintile"] = fa[fa["pos"] % 3 == 0].groupby("r20q").apply(lambda g: dayt(g, "x3"))
    hi = fa[(fa["clv"] > fa["clv"].quantile(2/3))].copy()
    hi["rq"] = pd.qcut(hi["ratio"].rank(method="first"), 3, labels=False)
    res = []
    for h in [1, 2, 3, 5]:
        g = hi[hi["pos"] % h == 0]
        for q in [0, 2]:
            r = dayt(g[g["rq"] == q], f"x{h}"); r["h"] = h; r["ratio_tercile"] = q; res.append(r)
    out["high-close: narrow vs wide by horizon"] = pd.DataFrame(res)
    hi["r5pos"] = hi["ret5d"] > hi["ret5d"].median()
    out["high-close x1 by prior 5d above/below median"] = hi.groupby("r5pos").apply(lambda g: dayt(g, "x1"))
    out["clv tercile x1 (day t)"] = fa.groupby(pd.qcut(fa["clv"].rank(method="first"), 3, labels=False)).apply(lambda g: dayt(g, "x1"))
    return out
