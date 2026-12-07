def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # drift per horizon: mean of non-overlapping grid returns over all windows
        drift = {}
        for h in (5, 10, 20):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rs) if rs else np.nan
        sd20 = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - 20, 20):
                sd20.append(c[i + 20] / c[i] - 1)
        usual = np.std(sd20, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            up = (r > 0).astype(float).where(r.notna())
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "fc": b["forecast"],
                "up20": up.rolling(20).mean(), "up40": up.rolling(40).mean(),
                "ret20": c / c.shift(20) - 1, "ret40": c / c.shift(40) - 1,
                "sw20": r.rolling(20).std(),
                "avgup20": r.where(r > 0).rolling(20, min_periods=5).mean(),
                "usual": usual,
            })
            for h in (5, 10, 20):
                f[f"fwd{h}"] = c.shift(-h) / c - 1 - drift[h]
                f[f"tot{h}"] = c.shift(-h) / c - 1
            f["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(f)
    d = pd.concat(rows)
    rc = d[d.rc]
    out = {}
    out["rc bars per coin"] = rc.groupby("coin").size()

    def slope(df, x, y):
        df = df[[x, y]].dropna()
        if len(df) < 10:
            return pd.Series({"n": len(df)})
        s = stats.linregress(df[x], df[y])
        return pd.Series({"n": len(df), "slope": s.slope, "t": s.slope / s.stderr, "ymean": df[y].mean()})

    res = {}
    for h in (5, 10, 20):
        g = rc[rc.pos % h == 0]
        for x in ("fc", "up20", "up40", "ret20", "ret40", "sw20"):
            res[f"h{h} {x}"] = slope(g, x, f"fwd{h}")
    out["slopes rc grid"] = pd.DataFrame(res).T
    # partial: up20 controlling ret20
    pr = {}
    for h in (5, 10, 20):
        g = rc[rc.pos % h == 0][["up20", "ret20", "sw20", f"fwd{h}"]].dropna()
        X = np.column_stack([np.ones(len(g)), g.up20, g.ret20, g.sw20])
        beta, *_ = np.linalg.lstsq(X, g[f"fwd{h}"], rcond=None)
        resid = g[f"fwd{h}"] - X @ beta
        s2 = resid.var(ddof=4)
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        pr[f"h{h}"] = pd.Series({"n": len(g), "b_up20": beta[1], "t_up20": beta[1]/se[1],
                                  "b_ret20": beta[2], "t_ret20": beta[2]/se[2],
                                  "b_sw20": beta[3], "t_sw20": beta[3]/se[3]})
    out["multi up20+ret20+sw20"] = pd.DataFrame(pr).T
    # quintiles h10 grid
    g = rc[rc.pos % 10 == 0].dropna(subset=["fwd10"])
    for x in ("up20", "sw20", "ret20", "fc"):
        q = pd.qcut(g[x], 4, duplicates="drop")
        out[f"q {x} h10"] = g.groupby(q, observed=True)["fwd10"].agg(["count", "mean"])
    g20 = rc[rc.pos % 20 == 0].dropna(subset=["fwd20"])
    out["fwd20 by coin"] = g20.groupby("coin")[["fwd20", "tot20"]].agg(["count", "mean"])
    out["fwd20 by year"] = g20.groupby("yr")[["fwd20", "tot20"]].agg(["count", "mean"])
    out["fc by coin"] = g20.groupby("coin").apply(lambda z: slope(z, "fc", "fwd20"))
    return out
