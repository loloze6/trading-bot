def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            lo = c.rolling(30).min(); hi = c.rolling(30).max()
            rp = 2 * (c - lo) / (hi - lo) - 1
            ts = pd.to_datetime(df["timestamp"])
            for h in [1, 2, 3, 5, 10]:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(df), h)
                drift.setdefault((coin, h), []).extend(fwd.iloc[idx].dropna().tolist())
                sub = pd.DataFrame({"coin": coin, "w": w, "h": h, "rp": rp.iloc[idx].values,
                                    "fwd": fwd.iloc[idx].values,
                                    "tr": df["regime_trend"].iloc[idx].values,
                                    "ag": df["regime_agitation"].iloc[idx].values,
                                    "year": ts.iloc[idx].dt.year.values,
                                    "day": ts.iloc[idx].dt.floor("D").values,
                                    "ret10": (c / c.shift(10) - 1).iloc[idx].values})
                rows.append(sub)
    d = pd.concat(rows).dropna(subset=["rp", "fwd"])
    d["drift"] = [np.mean(drift[(a, b)]) for a, b in zip(d.coin, d.h)]
    d["ex"] = d.fwd - d.drift
    d["reg"] = d.tr + "_" + d.ag
    def slope(s):
        if len(s) < 20: return pd.Series({"n": len(s)})
        x = s.rp.values; y = s.ex.values
        X = np.column_stack([np.ones_like(x), x])
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        g = pd.DataFrame({"d": s.day.values, "a": X[:, 0] * e, "b": X[:, 1] * e}).groupby("d")[["a", "b"]].sum().values
        G = len(g)
        V = XtXi @ (g.T @ g) @ XtXi * G / max(G - 1, 1)
        return pd.Series({"n": len(s), "days": G, "slope": b[1], "t": b[1] / np.sqrt(V[1, 1])})
    ca = d[d.reg == "choppy_agitated"]
    out = {}
    out["choppy_agitated slope by horizon"] = ca.groupby("h").apply(slope)
    out["all regimes slope by horizon"] = d.groupby(["reg", "h"]).apply(slope).reset_index().query("h in [5]")
    c5 = ca[ca.h == 5].copy()
    c5["q"] = pd.cut(c5.rp, [-1.01, -0.5, 0, 0.5, 0.9, 1.01])
    out["CA h5 by range bucket"] = c5.groupby("q").ex.agg(["count", "mean", "std"])
    c3 = ca[ca.h == 3].copy(); c3["q"] = pd.cut(c3.rp, [-1.01, -0.5, 0, 0.5, 0.9, 1.01])
    out["CA h3 by range bucket"] = c3.groupby("q").ex.agg(["count", "mean"])
    c10 = ca[ca.h == 10].copy(); c10["q"] = pd.cut(c10.rp, [-1.01, -0.5, 0, 0.5, 0.9, 1.01])
    out["CA h10 by range bucket"] = c10.groupby("q").ex.agg(["count", "mean"])
    out["CA h5 slope by coin"] = c5.groupby("coin").apply(slope)
    out["CA h5 slope by year"] = c5.groupby("year").apply(slope)
    out["CA h5 upper half: slope within rp>0"] = slope(c5[c5.rp > 0])
    out["CA h5 slope by window"] = c5.groupby("w").apply(slope)
    return out
