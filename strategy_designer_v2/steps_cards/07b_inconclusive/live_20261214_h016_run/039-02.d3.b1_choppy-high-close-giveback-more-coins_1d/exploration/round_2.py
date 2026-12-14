import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = [b["close"].astype(float).pct_change().dropna() for b in wins.values()]
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            h, l, c = [b[k].astype(float) for k in ("high", "low", "close")]
            rng = (h - l).replace(0, np.nan)
            cl = 2 * (c - l) / rng - 1
            clz = (cl - cl.rolling(60, min_periods=20).mean()) / cl.rolling(60, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "cl": cl, "clz": clz,
                "dist": (c - (h + l) / 2) / c,   # distance above mid-range, in % of price
                "dayret": c / c.shift(1) - 1,
                "range": rng / c,
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "x1": (c.shift(-1) / c - 1) - mu,
            })
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    r = df[df.reg & df.cl.notna() & df.x1.notna()].copy()

    def slope(g, x, y="x1"):
        g = g[[x, y, "day"]].dropna()
        if len(g) < 20:
            return pd.Series({"n": len(g)})
        xx = g[x] - g[x].mean(); yy = g[y] - g[y].mean()
        b_ = (xx * yy).sum() / (xx ** 2).sum()
        e = yy - b_ * xx
        sc = (xx * e).groupby(g["day"]).sum(); G = len(sc)
        var = (sc ** 2).sum() / (xx ** 2).sum() ** 2 * G / (G - 1)
        corr = g[x].corr(g[y])
        return pd.Series({"n": len(g), "days": G, "slope": b_, "t": b_ / np.sqrt(var), "corr": corr})

    out = {}
    out["slopes_by_signal"] = pd.DataFrame({k: slope(r, k) for k in ("cl", "clz", "dist", "dayret")}).T
    # joint regressions with clustered t
    def joint(g, xs):
        g = g[xs + ["x1", "day"]].dropna()
        X = np.column_stack([np.ones(len(g))] + [g[x].values for x in xs])
        y = g.x1.values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        S = pd.DataFrame(X * e[:, None]).groupby(g["day"].values).sum().values
        G = S.shape[0]
        V = XtX_inv @ (S.T @ S) @ XtX_inv * G / (G - 1)
        return pd.Series({**{f"b_{x}": beta[i + 1] for i, x in enumerate(xs)},
                          **{f"t_{x}": beta[i + 1] / np.sqrt(V[i + 1, i + 1]) for i, x in enumerate(xs)}, "n": len(g)})
    out["joint_cl_dayret"] = joint(r, ["cl", "dayret"])
    out["joint_dist_dayret"] = joint(r, ["dist", "dayret"])
    up = r[r.cl > 0]
    out["upper_half_slopes"] = pd.DataFrame({k: slope(up, k) for k in ("cl", "dist", "dayret")}).T
    r["dq"] = pd.qcut(r["dist"], 5, labels=False)
    out["dist_quintile_x1"] = r.groupby("dq").agg(n=("x1", "size"), dist=("dist", "mean"), x1=("x1", "mean"),
                                                  t=("x1", lambda s: s.mean() / s.std() * np.sqrt(len(s))))
    r["rq"] = pd.qcut(r["range"], 2, labels=["narrow", "wide"])
    r["cq"] = pd.qcut(r["cl"], 3, labels=["low", "mid", "high"])
    out["range_x_cl_mean_x1"] = r.pivot_table(index="cq", columns="rq", values="x1", aggfunc="mean")
    out["range_x_cl_n"] = r.pivot_table(index="cq", columns="rq", values="x1", aggfunc="size")
    out["dist_by_coin"] = r.groupby("coin").apply(lambda g: slope(g, "dist"))
    return out
