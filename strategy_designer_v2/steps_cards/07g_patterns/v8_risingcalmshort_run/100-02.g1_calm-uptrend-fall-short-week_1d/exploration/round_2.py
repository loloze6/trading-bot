def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            f = pd.DataFrame({"coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"])})
            f["pos"] = np.arange(len(b))
            f["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            f["z1"] = r1 / sd30
            f["dhi10"] = (c / c.rolling(10).max() - 1) / sd30
            f["dhi20"] = (c / c.rolling(20).max() - 1) / sd30
            f["dhi30"] = (c / c.rolling(30).max() - 1) / sd30
            f["dhi20raw"] = (c / c.rolling(20).max() - 1)
            f["day"] = f["ts"].dt.floor("D")
            f["wnum"] = int(w[1:])
            for h in (5, 10, 20):
                f[f"fr{h}"] = c.shift(-h) / c - 1
                f[f"sd{h}"] = sd30 * np.sqrt(h)
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    for h in (5, 10, 20):
        grid = d[(d["pos"] % h == 0)]
        drift = grid.groupby("coin")[f"fr{h}"].mean()
        g = grid[grid["rc"]].dropna(subset=[f"fr{h}"]).copy()
        g["sx"] = -(g[f"fr{h}"] - g["coin"].map(drift))
        for ft in ("dhi10", "dhi20", "dhi30", "dhi20raw", "z1"):
            x = g.dropna(subset=[ft]).copy()
            x["depth"] = -x[ft]
            # per-day aggregated regression: slope of sx on depth, clustered by day
            X = np.column_stack([np.ones(len(x)), x["depth"].values])
            y = x["sx"].values
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            e = y - X @ beta
            XtXi = np.linalg.inv(X.T @ X)
            S = np.zeros((2, 2))
            for _, idx in x.groupby("day").indices.items():
                s = X[idx].T @ e[idx]
                S += np.outer(s, s)
            V = XtXi @ S @ XtXi
            t = beta[1] / np.sqrt(V[1, 1])
            q = pd.qcut(x["depth"].rank(method="first"), 4, labels=False)
            m = x.groupby(q)["sx"].mean().round(4).tolist()
            early = x[x["wnum"] <= 12]; late = x[x["wnum"] > 12]
            r_e = stats.spearmanr(early["depth"], early["sx"])[0] if len(early) > 10 else np.nan
            r_l = stats.spearmanr(late["depth"], late["sx"])[0] if len(late) > 10 else np.nan
            out.setdefault("depth slope", []).append({"h": h, "feat": ft, "n": len(x), "days": x["day"].nunique(),
                "slope": round(beta[1], 4), "t_cl": round(t, 2), "quartiles shallow->deep": m,
                "rho w<=12": round(r_e, 3), "n e": len(early), "rho w>12": round(r_l, 3), "n l": len(late)})
    out["depth slope"] = pd.DataFrame(out["depth slope"])
    # deep vs shallow by coin, h10 dhi20
    grid = d[(d["pos"] % 10 == 0)]
    drift = grid.groupby("coin")["fr10"].mean()
    g = grid[grid["rc"]].dropna(subset=["fr10", "dhi20"]).copy()
    g["sx"] = -(g["fr10"] - g["coin"].map(drift))
    g["deep"] = g["dhi20"] < g["dhi20"].median()
    out["h10 dhi20 deep/shallow by coin"] = g.groupby(["coin", "deep"])["sx"].agg(["count", "mean"]).round(4)
    # all bars (no regime) for comparison h10
    a = grid.dropna(subset=["fr10", "dhi20"]).copy()
    a["sx"] = -(a["fr10"] - a["coin"].map(drift))
    a["reg"] = np.where(a["rc"], "rc", "other")
    a["q"] = a.groupby("reg")["dhi20"].transform(lambda s: pd.qcut(s.rank(method="first"), 4, labels=False))
    out["h10 dhi20 quartile (0=deep) by regime"] = a.groupby(["reg", "q"])["sx"].agg(["count", "mean"]).round(4)
    return out
