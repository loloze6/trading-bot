def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        mu = pd.concat([b["close"].astype(float).pct_change() for b in wins.values()]).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            rng = (h - l) / c
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r1": c.pct_change(), "r10": c / c.shift(10) - 1,
                "rm": rng / rng.rolling(20).mean(),
                "cl": ((c - l) / (h - l)).where(h > l),
                "f1": c.shift(-1) / c - 1 - mu,
                "f2": c.shift(-2) / c - 1 - 2 * mu,
                "f3": c.shift(-3) / c - 1 - 3 * mu,
                "f1raw": c.shift(-1) / c - 1,
                "pos_held": b["postRebalance_current_allocation"].astype(float),
                "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    fa = d[d.reg == "falling agitated"].copy()
    up = fa[fa.r1 > 0].copy()

    def summ(x):
        x = x.dropna(); n = len(x)
        return pd.Series({"n": n, "mean%": 100 * x.mean() if n else np.nan,
                          "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan,
                          "share>0": (x > 0).mean() if n else np.nan})
    out = {}
    out["FA all days next day (drift-adj)"] = summ(fa.f1)
    out["FA all days next day raw"] = summ(fa.f1raw)
    out["FA up days next day"] = summ(up.f1)
    out["FA down days next day"] = summ(fa[fa.r1 < 0].f1)
    # wide up days split by close location (upper wick = rejected rally)
    up["wide"] = (up.rm > up.rm.median()).map({True: "wide", False: "narrow"})
    up["clh"] = (up.cl > 0.5).map({True: "close upper half", False: "close lower half"})
    out["up days: width x close location, next day"] = up.groupby(["wide", "clh"]).f1.apply(summ).unstack()
    out["up days: width x close location, 2d grid"] = up[up.pos % 2 == 0].groupby(["wide", "clh"]).f2.apply(summ).unstack()
    # 10-day return state (rally inside the fall)
    fa["r10q"] = pd.qcut(fa.r10, 4, labels=False, duplicates="drop")
    out["FA by 10d return quartile, next day"] = fa.groupby("r10q").f1.apply(summ).unstack()
    out["FA by 10d return quartile, 3d grid"] = fa[fa.pos % 3 == 0].groupby("r10q").f3.apply(summ).unstack()
    up["r10q"] = pd.qcut(up.r10, 4, labels=False, duplicates="drop")
    out["up days by 10d return quartile, next day"] = up.groupby("r10q").f1.apply(summ).unstack()
    # by window: up days next day
    out["up days next day by window"] = up.groupby("win").f1.apply(summ).unstack()
    # the book's actual position gain on FA bars
    held = fa[fa.pos_held.abs() > 0]
    out["book position x next drift-adj return, bps"] = summ(held.pos_held * held.f1 * 100)
    # day-clustered t for up-day next-day, wide half
    wu = up[up.wide == "wide"]
    g = wu.groupby("day").f1.apply(lambda x: x.dropna().sum())
    cnt = wu.groupby("day").f1.count()
    m = g.sum() / cnt.sum()
    dev = wu.assign(dv=wu.f1 - m).groupby("day").dv.sum()
    out["wide up days next day mean%, day-clustered t"] = pd.Series({"mean%": 100 * m, "t": m * cnt.sum() / np.sqrt((dev ** 2).sum()), "days": len(g)})
    return out
