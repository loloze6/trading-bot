def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, ws in data["bars"].items():
        allr = []
        for w, b in ws.items():
            c = b["close"].astype(float)
            allr.append((c.shift(-1)/c - 1).dropna())
        mu = pd.concat(allr).mean() if allr else 0
        for w, b in ws.items():
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r = c/c.shift(1) - 1
            sd = r.rolling(30, min_periods=15).std().shift(1)
            d = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "z": r/sd, "loc": (h - c)/(h - l).replace(0, np.nan),
                "nx1": (c.shift(-1)/c - 1) - mu,
                "nx2": (c.shift(-2)/c - 1) - 2*mu,
                "nx3": (c.shift(-3)/c - 1) - 3*mu,
                "nx5": (c.shift(-5)/c - 1) - 5*mu,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
            })
            d["i"] = np.arange(len(d))
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = D["ts"].dt.floor("D")
    R = D[D["reg"]].copy()

    def ct(x, col):
        x = x[x[col].notna()]
        if len(x) < 5: return pd.Series({"n": len(x), "mean%": np.nan, "t_day": np.nan})
        m = x[col].mean()
        g = x.assign(e=x[col]-m).groupby("day")["e"].sum()
        se = np.sqrt((g**2).sum())/len(x)
        return pd.Series({"n": len(x), "days": x["day"].nunique(), "mean%": 100*m, "t_day": m/se if se > 0 else np.nan})

    out = {}
    dn = R[R["r"] < 0].copy()
    dn["zq"] = pd.qcut(dn["z"], 5, labels=False)
    # horizons by z quintile, non-overlapping grid per horizon
    res = {}
    for hz in [1, 2, 3, 5]:
        g = dn[dn["i"] % hz == 0]
        res[hz] = g.groupby("zq").apply(lambda x: ct(x, f"nx{hz}"))["mean%"]
        res[f"t{hz}"] = g.groupby("zq").apply(lambda x: ct(x, f"nx{hz}"))["t_day"]
    out["down z quintile x horizon (grid)"] = pd.DataFrame(res)
    # grading: slope of nx on -z among down days, and among deepest tercile
    from scipy import stats
    for hz in [1, 3]:
        g = dn[(dn["i"] % hz == 0) & dn[f"nx{hz}"].notna()]
        sl = stats.linregress(-g["z"], g[f"nx{hz}"])
        out[f"down slope nx{hz} on -z"] = f"slope {sl.slope:.5f}, t {sl.slope/sl.stderr:.2f}, n {len(g)}"
    # deepest quintile by year / coin / window halves, 3-day horizon
    deep = dn[dn["zq"] == 0]
    out["deep q0 by year nx1"] = deep.groupby(deep["ts"].dt.year).apply(lambda x: ct(x, "nx1"))
    out["deep q0 by year nx3"] = deep.groupby(deep["ts"].dt.year).apply(lambda x: ct(x, "nx3"))
    out["deep q0 by coin nx3"] = deep.groupby("coin").apply(lambda x: ct(x, "nx3"))
    # deep falls by close location
    deep2 = dn[dn["zq"] <= 1].copy()
    deep2["lh"] = (deep2["loc"] > deep2["loc"].median()).astype(int)
    out["deep q0-1 by low-close half nx1/nx3"] = pd.DataFrame({
        "nx1": deep2.groupby("lh").apply(lambda x: ct(x, "nx1"))["mean%"],
        "t1": deep2.groupby("lh").apply(lambda x: ct(x, "nx1"))["t_day"],
        "nx3": deep2.groupby("lh").apply(lambda x: ct(x, "nx3"))["mean%"],
        "t3": deep2.groupby("lh").apply(lambda x: ct(x, "nx3"))["t_day"]})
    # outside regime comparison: deep falls in other regimes
    O = D[~D["reg"] & (D["r"] < 0)].copy()
    O["zq"] = pd.qcut(O["z"], 5, labels=False)
    out["outside regime down z q nx1"] = O.groupby("zq").apply(lambda x: ct(x, "nx1"))
    # book position held on deep falls
    out["mean pos by z quintile"] = dn.groupby("zq")["pos"].mean()
    return out
