def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            r = c.pct_change()
            sma = c.rolling(20).mean()
            sd = r.rolling(20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos_i": np.arange(len(b)),
                "close": c, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "vr": v / v.rolling(30).mean(),
                "stretch": (c / sma - 1) / sd,
                "ret20": c / c.shift(20) - 1,
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
            })
            for h in (1, 3, 5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # coin drift per horizon (non-overlapping grid, all windows)
    drift = {}
    for h in (1, 3, 5, 10):
        g = A[(A.pos_i % h == 0)]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in (1, 3, 5, 10):
        A[f"x{h}"] = A[f"f{h}"] - A["coin"].map(drift[h])
    # book contributions decomposition
    A["contrib"] = A["alloc"] * A["f1"]
    A["mkt"] = A["alloc"] * A["coin"].map(drift[1])
    A["timing"] = A["contrib"] - A["mkt"]
    act = A[A.alloc.abs() > 1e-9].dropna(subset=["f1"])
    out["total contrib / market part / timing (sum)"] = pd.Series({
        "contrib": act.contrib.sum(), "mkt": act.mkt.sum(), "timing": act.timing.sum(), "n": len(act)})
    bc = act.groupby("coin").agg(n=("contrib", "size"), contrib=("contrib", "sum"), mkt=("mkt", "sum"),
                                 timing=("timing", "sum"), meanx1=("x1", "mean"))
    out["by coin"] = bc
    out["by window"] = act.groupby("win").agg(n=("contrib", "size"), contrib=("contrib", "sum"),
                                             timing=("timing", "sum")).reindex(sorted(act.win.unique(), key=lambda s: int(s[1:])))
    out["by agitation"] = act.groupby("agit").agg(n=("contrib", "size"), contrib=("contrib", "sum"),
                                                 timing=("timing", "sum"), meanx1=("x1", "mean"))
    s = act.contrib.sort_values(ascending=False)
    out["share of total contrib from top 20 / top 50 coin-days"] = pd.Series({
        "top20": s.head(20).sum() / s.sum(), "top50": s.head(50).sum() / s.sum(), "total": s.sum()})
    # groups on rising days
    R = A[A.trend == "rising"].copy()
    R["heavy"] = R.vr > 1
    R["above"] = R.stretch > 0
    res = []
    for h in (1, 3, 5, 10):
        g = R[R.pos_i % h == 0].dropna(subset=[f"x{h}", "vr", "stretch"])
        for (hv, ab), gg in g.groupby(["heavy", "above"]):
            x = gg[f"x{h}"]
            res.append({"h": h, "heavy": hv, "above": ab, "n": len(x), "mean_x": x.mean(),
                        "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out["rising: excess move by volume x above-mean, horizons"] = pd.DataFrame(res)
    # stretch quintiles on heavy rising days, horizons
    res = []
    for h in (1, 3, 5, 10):
        g = R[(R.pos_i % h == 0) & R.heavy & R.above].dropna(subset=[f"x{h}", "stretch"]).copy()
        g["q"] = pd.qcut(g.stretch, 5, labels=False)
        for q, gg in g.groupby("q"):
            x = gg[f"x{h}"]
            res.append({"h": h, "q": q, "n": len(x), "stretch": gg.stretch.mean(), "mean_x": x.mean(),
                        "t": x.mean() / (x.std() / np.sqrt(len(x)))})
    out["heavy & above: stretch quintile"] = pd.DataFrame(res)
    # volume ratio quintiles on rising days, all stretch
    res = []
    for h in (1, 5):
        g = R[R.pos_i % h == 0].dropna(subset=[f"x{h}", "vr"]).copy()
        g["q"] = pd.qcut(g.vr, 5, labels=False)
        for q, gg in g.groupby("q"):
            x = gg[f"x{h}"]
            res.append({"h": h, "q": q, "n": len(x), "vr": gg.vr.mean(), "mean_x": x.mean(),
                        "t": x.mean() / (x.std() / np.sqrt(len(x)))})
    out["rising: volume ratio quintile"] = pd.DataFrame(res)
    # by agitation on rising days, heavy & above vs rest, h=1 and 5
    res = []
    for h in (1, 5):
        g = R[R.pos_i % h == 0].dropna(subset=[f"x{h}", "vr", "stretch"])
        for (ag, act_), gg in g.groupby(["agit", g.heavy & g.above]):
            x = gg[f"x{h}"]
            res.append({"h": h, "agit": ag, "heavy_above": act_, "n": len(x), "mean_x": x.mean(),
                        "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out["rising by agitation"] = pd.DataFrame(res)
    return out
