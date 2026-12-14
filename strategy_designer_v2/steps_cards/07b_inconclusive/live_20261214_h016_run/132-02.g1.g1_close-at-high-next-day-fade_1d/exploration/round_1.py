def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allret = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allret.append(pd.Series(c).pct_change().dropna())
        mu = pd.concat(allret).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            o = b["open"].astype(float); v = b["volume"].astype(float)
            rng = (h - l).replace(0, np.nan)
            cl = (c - l) / rng
            dret = c.pct_change()
            vol20 = dret.rolling(20, min_periods=10).std().shift(1)
            vrat = v / v.rolling(20, min_periods=10).mean().shift(1)
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "cl": cl, "dret": dret, "z": dret / vol20, "vrat": vrat,
                "body": (c - o) / rng,
                "inreg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            for H in [1, 2, 3, 5]:
                df[f"r{H}"] = c.shift(-H) / c - 1 - mu * H
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    r = d[d.inreg & d.cl.notna() & d.r1.notna()].copy()
    out = {}
    out["n in regime"] = len(r)
    r["terc"] = pd.qcut(r.cl.rank(method="first"), 3, labels=["low", "mid", "high"])
    def tstat(a, b):
        return stats.ttest_ind(a.dropna(), b.dropna(), equal_var=False).statistic
    res = []
    for H in [1, 2, 3, 5]:
        x = r[r.pos % H == 0]
        hi = x[x.terc == "high"][f"r{H}"]; lo = x[x.terc == "low"][f"r{H}"]
        res.append([H, hi.mean(), lo.mean(), hi.mean() - lo.mean(), tstat(hi, lo), len(hi), len(lo)])
    out["by horizon hi-lo"] = pd.DataFrame(res, columns=["H", "hi", "lo", "diff", "t", "nhi", "nlo"])
    out["terc means r1"] = r.groupby("terc")[["r1", "r2", "r3"]].agg(["mean", "count"])
    # by coin
    g = []
    for k, x in r.groupby("coin"):
        hi = x[x.terc == "high"].r1; lo = x[x.terc == "low"].r1
        g.append([k, len(x), hi.mean(), lo.mean(), hi.mean() - lo.mean(), tstat(hi, lo) if len(hi) > 2 and len(lo) > 2 else np.nan])
    out["by coin"] = pd.DataFrame(g, columns=["coin", "n", "hi", "lo", "diff", "t"])
    # by window
    g = []
    for k, x in r.groupby("win"):
        hi = x[x.terc == "high"].r1; lo = x[x.terc == "low"].r1
        g.append([k, len(x), hi.mean(), lo.mean(), hi.mean() - lo.mean()])
    out["by window"] = pd.DataFrame(g, columns=["win", "n", "hi", "lo", "diff"])
    # day return direction & size
    r["up"] = r.dret > 0
    out["by up/down x terc r1"] = r.groupby(["up", "terc"]).r1.agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    r["zq"] = pd.qcut(r.z.rank(method="first"), 4, labels=["z1", "z2", "z3", "z4"])
    out["by day z quartile r1 r2 r3"] = r.groupby("zq")[["r1", "r2", "r3"]].mean()
    out["zq t r1"] = r.groupby("zq").r1.apply(lambda s: s.mean() / s.std() * np.sqrt(s.count()))
    rv = r.dropna(subset=["vrat"]).copy()
    rv["vq"] = pd.qcut(rv.vrat.rank(method="first"), 3, labels=["vlo", "vmid", "vhi"])
    out["high terc by volume r1"] = rv[rv.terc == "high"].groupby("vq")[["r1", "r2", "r3"]].agg(["mean", "count"])
    rally = rv[rv.z > 1]
    out["rally z>1 by volume"] = rally.groupby("vq")[["r1", "r2", "r3"]].agg(["mean", "count"])
    out["corr cl r1 spearman"] = stats.spearmanr(r.cl, r.r1).correlation
    out["corr z r1 spearman"] = stats.spearmanr(r.z, r.r1, nan_policy="omit").correlation
    return out
