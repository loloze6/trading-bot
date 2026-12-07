def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allr = {hz: [] for hz in (1, 3, 5, 10)}
        for w, b in wins.items():
            c = b["close"].reset_index(drop=True)
            for hz in (1, 3, 5, 10):
                idx = np.arange(0, len(c), hz)
                s = c.iloc[idx].values
                allr[hz].append(pd.Series(s[1:] / s[:-1] - 1))
        mus = {hz: pd.concat(allr[hz]).mean() for hz in allr}
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            for hz in (1, 3, 5, 10):
                b[f"ex{hz}"] = c.shift(-hz) / c - 1 - mus[hz]
            mr = (h - l).rolling(20).mean() / c
            for lb in (1, 3, 5, 10, 20):
                b[f"ret{lb}"] = c / c.shift(lb) - 1
                b[f"z{lb}"] = b[f"ret{lb}"] / (mr * np.sqrt(lb))
            hi3 = h.rolling(3).max(); lo3 = l.rolling(3).min()
            b["clv3"] = (c - lo3) / (hi3 - lo3)
            b["ratio"] = (hi3 - lo3) / (h - l).rolling(20).mean()
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["idx"] = np.arange(len(b))
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    def clus_slope(df, x, y):
        df = df.dropna(subset=[x, y])
        if len(df) < 20: return (np.nan, np.nan, len(df))
        X = np.column_stack([np.ones(len(df)), df[x].values]); Y = df[y].values
        beta = np.linalg.lstsq(X, Y, rcond=None)[0]; e = Y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, g in df.assign(e=e).groupby("day"):
            Xi = np.column_stack([np.ones(len(g)), g[x].values]); s = Xi.T @ g["e"].values
            meat += np.outer(s, s)
        V = XtXi @ meat @ XtXi
        return (beta[1], beta[1] / np.sqrt(V[1, 1]), len(df))
    res = []
    for hz in (1, 3, 5, 10):
        grid = d[d["inreg"] & (d["idx"] % hz == 0)]
        for x in ("z1", "z3", "z5", "z10", "z20", "clv3", "ratio"):
            s, t, n = clus_slope(grid, x, f"ex{hz}")
            res.append({"hz": hz, "x": x, "slope": s, "t": t, "n": n})
    out["slopes"] = pd.DataFrame(res)
    # robustness of z10 at 5d: without 2017, by coin
    grid5 = d[d["inreg"] & (d["idx"] % 5 == 0)]
    rb = []
    for name, sub in [("all", grid5), ("no2017", grid5[grid5.year != 2017]), ("2017", grid5[grid5.year == 2017])] + [(c, grid5[grid5.coin == c]) for c in grid5.coin.unique()]:
        for x in ("z3", "z10", "clv3"):
            s, t, n = clus_slope(sub, x, "ex5")
            rb.append({"sub": name, "x": x, "slope": s, "t": t, "n": n})
    out["robust_5d"] = pd.DataFrame(rb)
    g = grid5.dropna(subset=["z10", "ex5"]).copy()
    g["q"] = pd.qcut(g["z10"], 5, labels=False)
    out["z10_quint_5d"] = g.groupby("q").agg(n=("ex5", "size"), z10=("z10", "mean"), ex5_pct=("ex5", lambda x: x.mean()*100))
    g = grid5.dropna(subset=["clv3", "ex5"]).copy()
    g["q"] = pd.qcut(g["clv3"], 5, labels=False)
    out["clv3_quint_5d"] = g.groupby("q").agg(n=("ex5", "size"), clv=("clv3", "mean"), ex5_pct=("ex5", lambda x: x.mean()*100))
    # book: in-regime days, gain split by signal state at entry
    r = d[d["inreg"]].copy()
    r["gain"] = r["postRebalance_current_allocation"] * (r["ex1"])
    r["q10"] = pd.qcut(r["z10"], 3, labels=False)
    out["book_excess_gain_by_z10_tercile"] = r.groupby("q10").agg(days=("gain", "size"), excess_gain_sum=("gain", "sum"), pos=("postRebalance_current_allocation", "mean"))
    return out
