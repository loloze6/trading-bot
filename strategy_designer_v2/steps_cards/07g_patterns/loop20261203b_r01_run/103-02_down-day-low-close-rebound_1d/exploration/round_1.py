def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        allr = []
        for w, b in ws.items():
            c = b["close"].astype(float)
            allr.append((c.shift(-1)/c - 1).dropna())
        mu = pd.concat(allr).mean() if allr else 0
        for w, b in ws.items():
            b = b.copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r = c/c.shift(1) - 1
            sd = r.rolling(30, min_periods=15).std().shift(1)
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "z": r/sd,
                "loc": (h - c)/(h - l).replace(0, np.nan),
                "rng": ((h - l)/c.shift(1))/sd,
                "r3": c/c.shift(3) - 1, "r10": c/c.shift(10) - 1,
                "r3z": (c/c.shift(3) - 1)/(sd*np.sqrt(3)),
                "r10z": (c/c.shift(10) - 1)/(sd*np.sqrt(10)),
                "vr": b["volume"].astype(float)/b["volume"].astype(float).rolling(30, min_periods=15).mean().shift(1),
                "gap": (o/c.shift(1) - 1),
                "nx": (c.shift(-1)/c - 1) - mu,
                "nx3": (c.shift(-3)/c - 1) - 3*mu,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "bk": b["postRebalance_total_value"].astype(float),
            })
            d["bkn"] = d["bk"].shift(-1)/d["bk"] - 1
            d["pos_in_win"] = np.arange(len(d))
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = D["ts"].dt.floor("D")
    R = D[D["reg"] & D["nx"].notna()].copy()

    def ct(x, col="nx"):
        x = x[x[col].notna()]
        if len(x) < 5: return pd.Series({"n": len(x), "mean%": np.nan, "t_day": np.nan})
        dev = x.groupby("day")[col].sum()
        m = x[col].mean()
        g = x.assign(e=x[col]-m).groupby("day")["e"].sum()
        se = np.sqrt((g**2).sum())/len(x)
        return pd.Series({"n": len(x), "days": x["day"].nunique(), "mean%": 100*m, "t_day": m/se if se > 0 else np.nan})

    out = {}
    out["regime all"] = ct(R)
    R["zq"] = pd.qcut(R["z"], 6, labels=False, duplicates="drop")
    out["by z sextile (all regime days)"] = R.groupby("zq").apply(lambda x: pd.concat([ct(x), pd.Series({"zmean": x["z"].mean()})]))
    dn = R[R["r"] < 0].copy()
    dn["zq"] = pd.qcut(dn["z"], 5, labels=False)
    out["down days by z quintile"] = dn.groupby("zq").apply(lambda x: pd.concat([ct(x), pd.Series({"zmean": x["z"].mean()})]))
    dn["lq"] = pd.qcut(dn["loc"], 4, labels=False, duplicates="drop")
    out["down by loc quartile"] = dn.groupby("lq").apply(ct)
    for k in ["r3z", "r10z", "rng", "vr", "gap"]:
        R[k+"q"] = pd.qcut(R[k], 5, labels=False, duplicates="drop")
        out["all regime by " + k] = R.groupby(k+"q").apply(lambda x: pd.concat([ct(x), pd.Series({"m": x[k].mean()})]))
    R["wd"] = R["ts"].dt.weekday
    out["by weekday"] = R.groupby("wd").apply(ct)
    out["by year"] = R.groupby(R["ts"].dt.year).apply(ct)
    out["by coin"] = R.groupby("coin").apply(ct)
    up = R[R["r"] > 0]
    out["up days 3d by z tercile"] = up.assign(q=pd.qcut(up["z"], 3, labels=False)).groupby("q").apply(lambda x: ct(x, "nx3"))
    out["down days 3d by z tercile"] = dn.assign(q=pd.qcut(dn["z"], 3, labels=False)).groupby("q").apply(lambda x: ct(x, "nx3"))
    return out
