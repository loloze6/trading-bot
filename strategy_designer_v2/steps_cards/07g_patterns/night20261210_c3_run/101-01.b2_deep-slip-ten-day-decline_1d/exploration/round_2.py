def explore(data):
    import numpy as np, pandas as pd
    H = 10
    def clus_t(d, col, ycol):
        x = d[col].values; y = d[ycol].values
        X = np.column_stack([np.ones_like(x), x])
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for _, idx in d.groupby("day").indices.items():
            s = (X[idx] * e[idx, None]).sum(0); S += np.outer(s, s)
        G = d["day"].nunique()
        V = XtXi @ S @ XtXi * G / (G - 1)
        return beta[1], beta[1] / np.sqrt(V[1, 1]), len(d), G
    allrows = []
    for coin, wins in data["bars"].items():
        allg = {h: [] for h in (5, 10, 20)}
        for w, b in wins.items():
            c = b["close"].values
            for h in allg:
                for i in range(0, len(c) - h, h):
                    allg[h].append(c[i + h] / c[i] - 1)
        drift = {h: np.mean(v) for h, v in allg.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            vol30 = r.rolling(30, min_periods=20).std()
            f = pd.DataFrame({
                "slip": (c / c.rolling(20, min_periods=10).max() - 1) / vol30,
                "lowdist": (c / c.rolling(20, min_periods=10).min() - 1) / vol30,
                "ret20z": (c / c.shift(20) - 1) / (vol30 * np.sqrt(20)),
                "slip10": (c / c.rolling(10, min_periods=8).max() - 1) / vol30,
                "slip40": (c / c.rolling(40, min_periods=20).max() - 1) / vol30,
            })
            fc = b["forecast"]
            f["fc"] = fc
            f["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["coin"] = coin; f["window"] = w
            f["wnum"] = int(w[1:])
            f["pos"] = np.arange(len(f))
            for h in (5, 10, 20):
                f[f"us{h}"] = -((c.shift(-h) / c - 1) - drift[h])
            allrows.append(f)
    A = pd.concat(allrows)
    A = A[A["rc"]].copy()
    out = {}
    # grid 10, offset 0 (as measured) and averaged over all offsets (overlapping, informative only)
    res = {}
    for col in ["slip", "fc", "lowdist", "ret20z", "slip10", "slip40"]:
        for h in (5, 10, 20):
            g = A[(A["pos"] % h == 0)][[col, f"us{h}", "day", "wnum"]].dropna()
            if len(g) < 30: continue
            b_, t, n, G = clus_t(g, col, f"us{h}")
            e = g[g["wnum"] <= 13]; l = g[g["wnum"] > 13]
            te = clus_t(e, col, f"us{h}")[1] if len(e) > 20 else np.nan
            tl = clus_t(l, col, f"us{h}")[1] if len(l) > 20 else np.nan
            res[f"{col}_h{h}"] = {"slope": b_, "t": t, "n": n, "days": G, "t_w1_13": te, "t_w14_18": tl}
    out["slopes_grid"] = pd.DataFrame(res).T
    # slip quintiles at 10-day grid; total and unusual short
    g = A[A["pos"] % 10 == 0][["slip", "us10", "day", "coin"]].dropna()
    q = pd.qcut(g["slip"].rank(method="first"), 4, labels=["q1deep", "q2", "q3", "q4near"])
    out["slip_quartiles_h10"] = g.groupby(q).agg(slip=("slip", "mean"), us=("us10", "mean"), n=("us10", "count"))
    # per coin slope sign
    pc = {}
    for coin, d in g.groupby("coin"):
        if d["day"].nunique() >= 8:
            pc[coin] = dict(zip(["slope", "t", "n", "days"], clus_t(d, "slip", "us10")))
    out["slip_by_coin"] = pd.DataFrame(pc).T
    # correlation of raw slip with recorded forecast where recorded
    gg = A[["slip", "fc"]].dropna()
    out["corr_slip_forecast"] = gg.corr().iloc[0, 1]
    out["share_fc_zero"] = (A["fc"] == 0).mean()
    return out
