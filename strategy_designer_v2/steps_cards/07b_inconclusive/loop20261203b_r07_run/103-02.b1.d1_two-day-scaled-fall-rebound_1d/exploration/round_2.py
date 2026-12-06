def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, ws in data["bars"].items():
        allc = pd.concat([b["close"].pct_change() for b in ws.values()])
        cm = allc.mean()
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r1 = c.pct_change()
            vol = r1.rolling(90, min_periods=30).std()
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "ts": b["timestamp"],
                "fc": b["forecast"],
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "s2": (c / c.shift(2) - 1) / vol})
            for h in [1, 2, 3, 5]:
                d[f"f{h}"] = c.shift(-h) / c - 1 - h * cm
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = pd.to_datetime(D["ts"]).dt.floor("D")
    R = D[D["reg"]].dropna(subset=["s2"]).copy()
    def summ(g, col):
        g = g.dropna(subset=[col])
        if len(g) < 3: return pd.Series({"n": len(g)})
        m = g[col].mean()
        res = (g[col] - m).groupby(g["day"]).sum()
        se = np.sqrt((res ** 2).sum()) / len(g)
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean_%": 100 * m, "t": m / se})
    out = {}
    R["s2d"] = pd.qcut(R["s2"], 5, labels=False)
    tab = {}
    for h in [1, 2, 3, 5]:
        g = R[R["pos"] % h == 0]
        for q in range(5):
            tab[(f"h{h}", q)] = summ(g[g["s2d"] == q], f"f{h}")
        tab[(f"h{h}", "fc>0")] = summ(g[g["fc"] > 0], f"h{h}".replace("h", "f"))
    out["non-overlap grid, by quintile of 2d scaled ret (0=deepest fall)"] = pd.DataFrame(tab).T
    # slope by horizon, non-overlapping, on depth = -s2 for falls
    sl = {}
    for h in [1, 2, 3, 5]:
        g = R[(R["pos"] % h == 0) & (R["s2"] < 0)].dropna(subset=[f"f{h}"])
        x = -g["s2"]; y = g[f"f{h}"]
        X = np.column_stack([np.ones(len(x)), x]); beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for _, idx in g.groupby("day").groups.items():
            s = (X[g.index.get_indexer(idx)] * e.loc[idx].values[:, None]).sum(0); S += np.outer(s, s)
        V = XtX @ S @ XtX
        sl[f"h{h}"] = pd.Series({"n": len(g), "slope_%perunit": 100 * beta[1], "t": beta[1] / np.sqrt(V[1, 1])})
    out["slope of excess on fall depth, falls only, non-overlap"] = pd.DataFrame(sl).T
    return out
