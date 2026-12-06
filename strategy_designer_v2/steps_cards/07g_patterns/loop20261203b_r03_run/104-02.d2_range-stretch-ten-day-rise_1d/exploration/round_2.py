def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            b["rng1"] = (h - l) / c / vol20
            b["rng3"] = (h.rolling(3).max() - l.rolling(3).min()) / c / vol20
            b["r1z"] = r1 / vol20
            b["clv"] = (c - l) / (h - l).replace(0, np.nan)
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            for hh in (1, 2, 3, 5, 10):
                b[f"f{hh}"] = c.shift(-hh) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").astype(str)
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    def clustered_t(g, xcols, y):
        g = g.dropna(subset=xcols + [y])
        X = np.column_stack([np.ones(len(g))] + [g[x].values for x in xcols])
        Y = g[y].values
        beta, *_ = np.linalg.lstsq(X, Y, rcond=None)
        e = Y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((X.shape[1], X.shape[1]))
        for _, idx in g.reset_index(drop=True).groupby("day").indices.items():
            s = (X[idx] * e[idx, None]).sum(0); meat += np.outer(s, s)
        V = XtXi @ meat @ XtXi
        return beta[1:], beta[1:] / np.sqrt(np.diag(V)[1:]), len(g)
    res = {}; byc = {}; byy = {}
    for hh in (1, 2, 3, 5, 10):
        g = df[(df["pos"] % hh == 0) & df["ra"]].copy()
        drift = df[(df["pos"] % hh == 0)].groupby("coin")[f"f{hh}"].mean()
        g["ex"] = g[f"f{hh}"] - g["coin"].map(drift)
        g["exs"] = g["ex"] / g.groupby("coin")[f"f{hh}"].transform("std")
        for name, xs in [("rng1", ["rng1"]), ("rng3", ["rng3"]), ("rng1+rng3", ["rng1", "rng3"]),
                         ("rng1+r1z", ["rng1", "r1z"]), ("clv", ["clv"])]:
            bt, t, n = clustered_t(g, xs, "ex")
            res[(hh, name)] = {"n": n, "b1": bt[0], "t1": t[0], "t2": t[1] if len(t) > 1 else np.nan}
        if hh == 3:
            for c_, gg in g.groupby("coin"):
                gg = gg.dropna(subset=["rng1", "ex"])
                byc[c_] = {"n": len(gg), "rho": stats.spearmanr(gg["rng1"], gg["ex"])[0]}
            for y_, gg in g.groupby("yr"):
                gg = gg.dropna(subset=["rng1", "ex"])
                if len(gg) > 8:
                    byy[y_] = {"n": len(gg), "rho": stats.spearmanr(gg["rng1"], gg["ex"])[0]}
            gg = g.dropna(subset=["rng1", "ex", "r1z"]).copy()
            gg["up"] = gg["r1z"] > 0
            gg["q"] = pd.qcut(gg["rng1"].rank(method="first"), 3, labels=False)
            out["h3_rng1_tercile_by_dayside"] = gg.groupby(["up", "q"])["ex"].agg(["mean", "count"])
            # grid-offset robustness
    out["reg"] = pd.DataFrame(res).T
    out["h3_rng1_by_coin"] = pd.DataFrame(byc).T
    out["h3_rng1_by_year"] = pd.DataFrame(byy).T
    off = {}
    for o in (0, 1, 2):
        g = df[((df["pos"] - o) % 3 == 0) & (df["pos"] >= o) & df["ra"]].copy()
        drift = df[(df["pos"] % 3 == 0)].groupby("coin")["f3"].mean()
        g["ex"] = g["f3"] - g["coin"].map(drift)
        bt, t, n = clustered_t(g, ["rng1"], "ex")
        off[o] = {"n": n, "t": t[0]}
    out["h3_rng1_grid_offsets"] = pd.DataFrame(off).T
    return out
