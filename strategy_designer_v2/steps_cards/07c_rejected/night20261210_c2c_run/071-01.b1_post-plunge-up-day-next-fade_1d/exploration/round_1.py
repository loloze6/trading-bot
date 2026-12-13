def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allret = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            allret.append(r1.dropna())
            sw = r1.rolling(20, min_periods=10).std()
            p5 = c.shift(1) / c.shift(6) - 1
            df = pd.DataFrame({
                "coin": coin, "win": w, "year": pd.to_datetime(b["timestamp"]).dt.year,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "r1": r1, "sw": sw, "p5": p5,
                "n1": c.shift(-1) / c - 1, "n2": c.shift(-2) / c - 1,
                "n3": c.shift(-3) / c - 1, "n5": c.shift(-5) / c - 1,
                "fc": b["forecast"],
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = pd.concat(allret).mean()
    d["z"] = d["r1"] / d["sw"]
    d["p5z"] = d["p5"] / (d["sw"] * np.sqrt(5))
    out = {}
    out["mean daily coin return all windows"] = mu
    fa = d[(d.trend == "falling") & (d.agit == "agitated")]
    fc = d[(d.trend == "falling") & (d.agit == "calm")]
    def summ(x, col="n1", h=1):
        x = x.dropna(subset=[col])
        e = x[col] - mu * h
        n = len(e)
        if n < 3:
            return pd.Series({"n": n})
        return pd.Series({"n": n, "mean_next": x[col].mean(), "mean_excess": e.mean(),
                          "t": e.mean() / (e.std() / np.sqrt(n)), "share_up": (x[col] > 0).mean()})
    res = {}
    for nm, sub in [("FA up", fa[fa.r1 > 0]), ("FA down", fa[fa.r1 < 0]),
                    ("FC up", fc[fc.r1 > 0]), ("FC down", fc[fc.r1 < 0]),
                    ("FA all", fa), ("all up", d[d.r1 > 0])]:
        res[nm] = summ(sub)
    out["next-day by group"] = pd.DataFrame(res).T
    # terciles of up-day z in FA, and of prior 5d in FA up days
    up = fa[fa.r1 > 0].dropna(subset=["z", "p5z", "n1"]).copy()
    up["zq"] = pd.qcut(up["z"], 3, labels=["small", "mid", "large"])
    up["pq"] = pd.qcut(up["p5z"], 3, labels=["steep drop", "mid", "rise"])
    g = {}
    for h, col in [(1, "n1"), (2, "n2"), (3, "n3"), (5, "n5")]:
        for q in ["small", "mid", "large"]:
            s = summ(up[up.zq == q], col, h); g[(f"z_{q}", h)] = s
        for q in ["steep drop", "mid", "rise"]:
            s = summ(up[up.pq == q], col, h); g[(f"p5_{q}", h)] = s
    out["FA up days terciles (overlap for h>1)"] = pd.DataFrame(g).T
    # correlations
    cr = {}
    for col in ["n1", "n2", "n3", "n5"]:
        x = up.dropna(subset=[col])
        cr[col] = pd.Series({"spearman_z": stats.spearmanr(x.z, x[col])[0],
                             "spearman_p5z": stats.spearmanr(x.p5z, x[col])[0], "n": len(x)})
    out["FA up corr"] = pd.DataFrame(cr).T
    # down days in FA by z terciles
    dn = fa[fa.r1 < 0].dropna(subset=["z", "n1"]).copy()
    dn["zq"] = pd.qcut(dn["z"], 3, labels=["large fall", "mid", "small fall"])
    out["FA down days next"] = dn.groupby("zq").apply(lambda x: summ(x))
    # by coin and year, FA up days
    out["FA up by coin"] = up.groupby("coin").apply(lambda x: summ(x))
    out["FA up by year"] = up.groupby("year").apply(lambda x: summ(x))
    # all FA days by year
    out["FA all by year"] = fa.groupby("year").apply(lambda x: summ(x))
    return out
