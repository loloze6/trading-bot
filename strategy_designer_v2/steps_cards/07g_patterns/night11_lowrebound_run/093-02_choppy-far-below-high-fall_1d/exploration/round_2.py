import numpy as np, pandas as pd
from scipy import stats

def cl_t(y, x=None, days=None):
    # mean t clustered by day (if x None), else slope t clustered by day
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
            c = b["close"].astype(float)
            r1 = c.pct_change()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "day": ts.dt.floor("D"),
                "wd": ts.dt.weekday, "reg": b["regime"].astype(str),
                "dist": (c / c.rolling(30, min_periods=10).max() - 1) * 100,
                "past5": (c / c.shift(5) - 1) * 100, "past10": (c / c.shift(10) - 1) * 100,
                "rng": ((b["high"] - b["low"]) / c).astype(float),
                "clpos": ((c - b["low"]) / (b["high"] - b["low"])).astype(float),
                "vol10": r1.rolling(10, min_periods=5).std(),
                "fwd5": c.shift(-5) / c - 1, "fwd1": c.shift(-1) / c - 1, "r1": r1})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    out["regimes"] = A["reg"].value_counts()
    G = A[A["pos"] % 5 == 0].dropna(subset=["fwd5"]).copy()
    G["drift"] = G.groupby("coin")["fwd5"].transform("mean")
    G["ex"] = G["fwd5"] - G["drift"]
    G["ch"] = np.where(G["reg"] == "unknown", "choppy", "other")
    res = []
    for prof, g in G.groupby("ch"):
        for v in ["dist", "past5", "past10"]:
            h = g.dropna(subset=[v])
            s, t = cl_t(h["ex"].values, h[v].values / 10, h["day"].values)
            res.append({"prof": prof, "var": v, "n": len(h), "days": h["day"].nunique(), "slope_per10%": s*100, "t_cl": t})
        # past5 scaled by own vol
        h = g.dropna(subset=["past5", "vol10"]); z = h["past5"] / (h["vol10"] * 100 * np.sqrt(5))
        s, t = cl_t(h["ex"].values, z.values, h["day"].values)
        res.append({"prof": prof, "var": "past5_z", "n": len(h), "days": h["day"].nunique(), "slope_per10%": s*100, "t_cl": t})
    out["slopes"] = pd.DataFrame(res)
    C = G[G["ch"] == "choppy"].dropna(subset=["past5"]).copy()
    C["q"] = pd.qcut(C["past5"].rank(method="first"), 5, labels=False)
    out["choppy_past5Q"] = C.groupby("q").apply(lambda g: pd.Series({"n": len(g), "days": g["day"].nunique(),
        "mean_past5": g["past5"].mean(), "ex%": g["ex"].mean()*100, "t_cl": cl_t(g["ex"].values, None, g["day"].values)[1]}))
    C["half"] = np.where(C["win"].str[1:].astype(int) <= 14, "w5-14", "w15-18")
    r2 = []
    for hf, g in C.groupby("half"):
        s, t = cl_t(g["ex"].values, g["past5"].values / 10, g["day"].values)
        r2.append({"half": hf, "n": len(g), "slope": s*100, "t": t})
    out["choppy_past5_by_half"] = pd.DataFrame(r2)
    # weekday next-day return, drift removed, day-clustered
    D = A.dropna(subset=["fwd1"]).copy()
    D["ex1"] = D["fwd1"] - D.groupby("coin")["fwd1"].transform("mean")
    D["next_wd"] = (D["wd"] + 1) % 7
    out["weekday_of_return"] = D.groupby("next_wd").apply(lambda g: pd.Series({"n": len(g), "days": g["day"].nunique(),
        "ex%": g["ex1"].mean()*100, "t_cl": cl_t(g["ex1"].values, None, g["day"].values)[1]}))
    # close position in range -> next day, all bars
    E = D.dropna(subset=["clpos", "rng"])
    E = E[np.isfinite(E["clpos"])]
    s, t = cl_t(E["ex1"].values, E["clpos"].values, E["day"].values)
    out["clpos_next1"] = pd.Series({"n": len(E), "slope%": s*100, "t": t})
    # book daily returns: biggest days
    B = pd.concat([d.assign(coin=c, win=w) for c, ws in data["days"].items() for w, d in ws.items()])
    bd = B.groupby(["win", "day"])["book_return"].mean().dropna()
    out["book_tail"] = pd.Series({"days": len(bd), "mean": bd.mean(), "share_sum_worst5%": bd[bd <= bd.quantile(0.05)].sum()/bd.sum(),
                                  "share_sum_best5%": bd[bd >= bd.quantile(0.95)].sum()/bd.sum()})
    return out
