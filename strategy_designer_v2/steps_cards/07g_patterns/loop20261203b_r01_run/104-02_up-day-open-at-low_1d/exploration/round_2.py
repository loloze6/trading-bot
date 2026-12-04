def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            if n < 10:
                continue
            c = b["close"].values; o = b["open"].values; hi = b["high"].values; lo = b["low"].values
            rng = np.where(hi - lo > 0, hi - lo, np.nan)
            fwd = np.full(n, np.nan); fwd[:n-H] = c[H:] / c[:n-H] - 1
            out_ = {}
            for L in (5, 10, 20):
                h = pd.Series(hi).rolling(L, min_periods=max(3, L//2)).max().values
                l = pd.Series(lo).rolling(L, min_periods=max(3, L//2)).min().values
                out_[f"pos{L}"] = (c - l) / np.where(h - l > 0, h - l, np.nan)
            r3p = np.full(n, np.nan); r3p[3:] = c[3:] / c[:-3] - 1
            absr = pd.Series(np.abs(pd.Series(c).pct_change().values))
            v20 = absr.rolling(20, min_periods=10).mean().values
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(n),
                               "grid": np.arange(n) % H == 0,
                               "ca": ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values,
                               "up": c > o, "closeloc": (c - lo) / rng, "openlow": (o - lo) / rng,
                               "r3pz": r3p / (v20 * np.sqrt(3)), "fwd": fwd, "day": ts.dt.floor("D").values,
                               "year": ts.dt.year.values, **out_})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    g = d[d.grid & d.fwd.notna()]
    d["ex"] = d["fwd"] - d["coin"].map(g.groupby("coin")["fwd"].mean())
    d["exz"] = d["ex"] / d["coin"].map(g.groupby("coin")["fwd"].std())
    ca = d[d.ca & d.grid & d.ex.notna()].copy()
    res = {}
    def clslope(sub, x):
        s = sub[[x, "exz", "day"]].dropna()
        X = s[x].values - s[x].mean(); y = s["exz"].values
        b1 = (X * y).sum() / (X * X).sum()
        e = y - y.mean() - b1 * X
        sc = pd.Series(X * e).groupby(s["day"].values).sum()
        G = len(sc)
        se = np.sqrt(G / (G - 1) * (sc ** 2).sum()) / (X * X).sum()
        rho = stats.spearmanr(s[x], s["exz"]).correlation
        return f"slope={b1:.4f} t={b1/se:.2f} n={len(s)} days={G} spearman={rho:.3f}"
    for x in ["pos5", "pos10", "pos20", "r3pz", "closeloc"]:
        res[f"slope exz on {x}, all ca"] = clslope(ca, x)
    res["slope exz on openlow, ca up"] = clslope(ca[ca.up], "openlow")
    res["slope exz on closeloc, ca up"] = clslope(ca[ca.up], "closeloc")
    res["slope exz on closeloc, ca down"] = clslope(ca[~ca.up], "closeloc")
    res["slope exz on pos10, ca up"] = clslope(ca[ca.up], "pos10")
    res["slope exz on pos10, ca down"] = clslope(ca[~ca.up], "pos10")
    # stability of pos10 across years and coins: low-tercile minus high-tercile mean ex
    ca["t3"] = pd.qcut(ca["pos10"].rank(method="first"), 3, labels=False)
    res["pos10 tercile mean ex by year"] = ca.pivot_table(index="year", columns="t3", values="ex", aggfunc="mean").round(4)
    res["pos10 tercile mean ex by coin"] = ca.pivot_table(index="coin", columns="t3", values="ex", aggfunc="mean").round(4)
    res["pos10 tercile n"] = ca.groupby("t3")["ex"].agg(["size", "mean", "std"]).round(4)
    # outside the regime, same slope for reference
    oth = d[~d.ca & d.grid & d.ex.notna()]
    res["slope exz on pos10, outside ca"] = clslope(oth, "pos10")
    # book daily on regime days: largest gains/losses pos10 context
    return res
