def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            low3 = c.shift(1).rolling(3).min()
            push = (c - low3) / low3 / sd30
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            rng = (b["high"] - b["low"]).astype(float)
            clv = (c - b["low"]) / rng.replace(0, np.nan)
            hi20 = c.rolling(20, min_periods=10).max()
            d = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "push": push, "r1z": r1 / sd30, "r5z": (c / c.shift(5) - 1) / sd30,
                "r10z": (c / c.shift(10) - 1) / sd30, "dhi20z": (c / hi20 - 1) / sd30,
                "clv": clv, "vratio": sd30 / r1.rolling(90, min_periods=60).std(),
                "volz": np.log(b["volume"].astype(float) / b["volume"].astype(float).rolling(20, min_periods=10).mean()),
                "fwd": fwd, "fwd1": fwd1, "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
            })
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    drift = df[df.pos % H == 0].groupby("coin")["fwd"].mean()
    df["ex"] = df["fwd"] - df["coin"].map(drift)
    g = df[(df.pos % H == 0) & df.ra & df.ex.notna()].copy()
    g["day"] = g.ts.dt.floor("D")
    out = {}
    out["n grid RA cases, days"] = f"{len(g)} cases, {g.day.nunique()} days, mean ex {g.ex.mean():.4f}"
    def tday(s, days):
        x = pd.DataFrame({"e": s.values, "d": days.values}).groupby("d")["e"].sum()
        n = len(s)
        if n < 3: return np.nan
        m = s.mean()
        dev = pd.DataFrame({"e": s.values - m, "d": days.values}).groupby("d")["e"].sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return m / se if se > 0 else np.nan
    def bucket(col, q=5):
        x = g[g[col].notna()].copy()
        x["b"] = pd.qcut(x[col], q, duplicates="drop")
        res = x.groupby("b", observed=True).apply(lambda s: pd.Series({
            "n": len(s), "mid": s[col].median(), "mean_ex": s.ex.mean(), "t": tday(s.ex, s.day),
            "hit": (s.fwd > 0).mean()}))
        return res.round(4)
    for col in ["push", "r1z", "r5z", "r10z", "dhi20z", "clv", "vratio", "volz"]:
        out["q " + col] = bucket(col)
    g["wd"] = g.ts.dt.dayofweek
    out["weekday"] = g.groupby("wd").apply(lambda s: pd.Series({"n": len(s), "mean_ex": s.ex.mean(), "t": tday(s.ex, s.day)})).round(4)
    g["yr"] = g.ts.dt.year
    out["year"] = g.groupby("yr").apply(lambda s: pd.Series({"n": len(s), "mean_ex": s.ex.mean(), "t": tday(s.ex, s.day)})).round(4)
    out["coin"] = g.groupby("coin").apply(lambda s: pd.Series({"n": len(s), "mean_ex": s.ex.mean(), "t": tday(s.ex, s.day)})).round(4)
    # Spearman
    sp = {}
    for col in ["push", "r1z", "r5z", "r10z", "dhi20z", "clv", "vratio", "volz"]:
        x = g[[col, "ex"]].dropna()
        rho, p = stats.spearmanr(x[col], x.ex)
        sp[col] = (round(rho, 4), round(p, 4), len(x))
    out["spearman vs ex"] = pd.DataFrame(sp, index=["rho", "p", "n"]).T
    return out
