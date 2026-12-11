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
            p10 = c.shift(1) / c.shift(11) - 1
            pos = np.arange(len(b))
            df = pd.DataFrame({
                "coin": coin, "win": w, "year": pd.to_datetime(b["timestamp"]).dt.year,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "r1": r1, "sw": sw, "p5": p5, "p10": p10, "pos": pos,
                "n1": c.shift(-1) / c - 1, "n2": c.shift(-2) / c - 1, "n3": c.shift(-3) / c - 1,
                "fc": b["forecast"].astype(float),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = pd.concat(allret).mean()
    d["p5z"] = d["p5"] / (d["sw"] * np.sqrt(5))
    d["p10z"] = d["p10"] / (d["sw"] * np.sqrt(10))
    d["z"] = d["r1"] / d["sw"]
    def summ(x, col="n1", h=1):
        x = x.dropna(subset=[col])
        e = x[col] - mu * h
        n = len(e)
        if n < 3:
            return pd.Series({"n": n})
        return pd.Series({"n": n, "mean_excess": e.mean(),
                          "t": e.mean() / (e.std() / np.sqrt(n)), "share_up": (x[col] > 0).mean()})
    out = {}
    fa = d[(d.trend == "falling") & (d.agit == "agitated")]
    fc = d[(d.trend == "falling") & (d.agit == "calm")]
    for nm, reg in [("FA", fa), ("FC", fc)]:
        up = reg[(reg.r1 > 0)].dropna(subset=["p5z", "n1"]).copy()
        up["pq"] = pd.qcut(up["p5z"], 4, labels=["q1 steepest", "q2", "q3", "q4 rise"])
        g = {}
        for h, col in [(1, "n1"), (2, "n2"), (3, "n3")]:
            for q in ["q1 steepest", "q2", "q3", "q4 rise"]:
                g[(q, h)] = summ(up[up.pq == q], col, h)
        out[f"{nm} up days quartiles of prior 5d z"] = pd.DataFrame(g).T
    # within FA up days with negative p5: correlation and by coin/year steepest half
    up = fa[(fa.r1 > 0) & (fa.p5 < 0)].dropna(subset=["p5z", "n1"]).copy()
    out["FA up neg p5: n"] = len(up)
    cr = {}
    for col in ["n1", "n2", "n3"]:
        x = up.dropna(subset=[col])
        cr[col] = pd.Series({"spearman_p5z": stats.spearmanr(x.p5z, x[col])[0],
                             "p": stats.spearmanr(x.p5z, x[col])[1], "n": len(x)})
    out["FA up neg p5 corr"] = pd.DataFrame(cr).T
    up["half"] = np.where(up.p5z <= up.p5z.median(), "steep", "mild")
    out["FA up neg p5 halves by coin, h1"] = up.groupby(["coin", "half"]).apply(lambda x: summ(x))
    out["FA up neg p5 halves by year, h1"] = up.groupby(["year", "half"]).apply(lambda x: summ(x))
    # 10-day prior return as situation
    up2 = fa[(fa.r1 > 0)].dropna(subset=["p10z", "n1"]).copy()
    up2["pq"] = pd.qcut(up2["p10z"], 3, labels=["steep", "mid", "rise"])
    g = {}
    for h, col in [(1, "n1"), (2, "n2")]:
        for q in ["steep", "mid", "rise"]:
            g[(q, h)] = summ(up2[up2.pq == q], col, h)
    out["FA up terciles prior 10d z"] = pd.DataFrame(g).T
    # non-overlapping 2-day grid check: steep third
    up["q"] = pd.qcut(up["p5z"], 3, labels=["steep", "mid", "mild"])
    g2 = up[up.pos % 2 == 0]
    out["FA up neg p5 terciles h2 even grid"] = g2.groupby("q").apply(lambda x: summ(x, "n2", 2))
    # forecast-based: test's own cases in this half
    tc = d[d.fc < 0].dropna(subset=["n1"]).copy()
    tc["fq"] = pd.qcut(tc["fc"], 3, labels=["strongest", "mid", "weakest"])
    out["test cases by forecast tercile h1"] = tc.groupby("fq").apply(lambda x: summ(x))
    out["test cases forecast vs p5z spearman"] = stats.spearmanr(tc.fc, tc.p5z, nan_policy="omit")[0]
    return out
