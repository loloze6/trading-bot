import numpy as np, pandas as pd
from scipy import stats

def cl_t(y, x=None, days=None):
    y = np.asarray(y, float); d = np.asarray(days)
    if x is None:
        m = y.mean(); dev = pd.Series(y - m).groupby(d).sum()
        se = np.sqrt((dev**2).sum()) / len(y)
        return m, m/se if se > 0 else np.nan
    x = np.asarray(x, float); X = np.column_stack([np.ones_like(x), x])
    XtX = np.linalg.inv(X.T @ X); b = XtX @ X.T @ y; e = y - X @ b
    S = pd.DataFrame(X * e[:, None]).groupby(d).sum().values
    V = XtX @ (S.T @ S) @ XtX
    return b[1], b[1]/np.sqrt(V[1, 1])

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); r1 = c.pct_change()
            ts = pd.to_datetime(b["timestamp"])
            v30 = r1.rolling(30, min_periods=20).std()
            vr = v30.rolling(365, min_periods=120).apply(lambda x: (x <= x[-1]).mean(), raw=True)
            rows.append(pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "day": ts.dt.floor("D"),
                "reg": b["regime"].astype(str), "dist": (c / c.rolling(30, min_periods=10).max() - 1) * 100,
                "past5": (c / c.shift(5) - 1) * 100, "vr": vr,
                "fwd5": c.shift(-5) / c - 1, "fwd3": c.shift(-3) / c - 1, "fwd10": c.shift(-10) / c - 1}))
    A = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for H, col in [(3, "fwd3"), (5, "fwd5"), (10, "fwd10")]:
        G = A[A["pos"] % H == 0].dropna(subset=[col]).copy()
        G["ex"] = G[col] - G.groupby("coin")[col].transform("mean")
        lo, hi = G["ex"].quantile([0.01, 0.99]); G["exw"] = G["ex"].clip(lo, hi)
        C = G[G["reg"] == "unknown"]
        for v in ["dist", "past5"]:
            h = C.dropna(subset=[v])
            s, t = cl_t(h["ex"].values, h[v].values / 10, h["day"].values)
            sw, tw = cl_t(h["exw"].values, h[v].values / 10, h["day"].values)
            rk = stats.spearmanr(h[v], h["ex"])
            res.append({"H": H, "var": v, "n": len(h), "days": h["day"].nunique(), "slope10": s*100, "t": t,
                        "t_winsor": tw, "spearman": rk.correlation, "p_sp": rk.pvalue})
        if H == 5:
            h = C.dropna(subset=["dist", "vr"]).copy()
            h["ag"] = np.where(h["vr"] > 0.5, "agit", "calm")
            r = []
            for ag, g in h.groupby("ag"):
                for v in ["dist", "past5"]:
                    s, t = cl_t(g["exw"].values, g[v].values / 10, g["day"].values)
                    r.append({"ag": ag, "var": v, "n": len(g), "slope10": s*100, "t": t})
            out["choppy_by_agitation_H5"] = pd.DataFrame(r)
            h = C.dropna(subset=["dist"]).copy()
            h["q"] = pd.qcut(h["dist"].rank(method="first"), 3, labels=False)
            out["choppy_dist_terciles_winsor"] = h.groupby("q").apply(lambda g: pd.Series({"n": len(g),
                "mean_dist": g["dist"].mean(), "ex%": g["exw"].mean()*100, "t": cl_t(g["exw"].values, None, g["day"].values)[1]}))
            r = []
            for coin, g in h.groupby("coin"):
                if len(g) >= 10:
                    r.append({"coin": coin, "n": len(g), "corr": np.corrcoef(g["dist"], g["exw"])[0, 1]})
            out["choppy_dist_by_coin"] = pd.DataFrame(r)
    out["choppy_slopes"] = pd.DataFrame(res)
    return out
