import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            b["fwd"] = c.shift(-H) / c - 1
            b["r30"] = c / c.shift(30) - 1
            b["r20"] = c / c.shift(20) - 1
            hi = b["high"].rolling(30).max(); lo = b["low"].rolling(30).min()
            b["pos30"] = (c - lo) / (hi - lo)
            hi20 = b["high"].rolling(20).max(); lo20 = b["low"].rolling(20).min()
            b["pos20"] = (c - lo20) / (hi20 - lo20)
            b["dd30"] = c / b["high"].rolling(30).max() - 1
            b["fc"] = b["forecast"]
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(len(b))
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    g0 = df[df.pos % H == 0]
    drift = g0.groupby("coin")["fwd"].mean()
    df["ex"] = df["fwd"] - df["coin"].map(drift)
    out = {}
    def clus_t(s, col):
        # day-clustered slope t of ex on col
        s = s.dropna(subset=[col, "ex"])
        X = np.column_stack([np.ones(len(s)), s[col].values]); y = s.ex.values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, idx in s.reset_index(drop=True).groupby("day").groups.items():
            xi = X[idx]; ei = e[idx]; u = xi.T @ ei; meat += np.outer(u, u)
        G = s.day.nunique(); n = len(s)
        V = XtXi @ meat @ XtXi * G/(G-1) * (n-1)/(n-2)
        return beta[1], beta[1]/np.sqrt(V[1, 1]), n, G
    res = []
    for off in range(H):
        g = df[(df.pos % H == off) & df.cc & df.ex.notna()]
        dm = g.groupby("day")["ex"].sum()
        r = {"off": off, "n": len(g), "days": g.day.nunique(), "mean_ex": g.ex.mean(),
             "t_daysum": dm.mean()/(dm.std()/np.sqrt(len(dm))) * 1.0}
        for col in ["r30", "pos30", "pos20", "dd30"]:
            b, t, n, G = clus_t(g, col)
            r["slope_" + col] = b; r["t_" + col] = t
        gn = g[g.r30 < 0]
        if len(gn) > 5:
            r["n_r30neg"] = len(gn); r["mean_ex_r30neg"] = gn.ex.mean()
            b, t, n, G = clus_t(gn, "pos30"); r["t_pos30_in_neg"] = t
        res.append(r)
    out["by grid offset"] = pd.DataFrame(res).set_index("off")
    # all bars cc (overlapping, info only): quintiles pos30, by coin
    a = df[df.cc & df.ex.notna() & df.pos30.notna()].copy()
    a["qq"] = pd.qcut(a.pos30, 5, labels=False)
    out["all cc bars pos30 quintile x coin mean ex"] = a.pivot_table(index="qq", columns="coin", values="ex", aggfunc="mean")
    out["all cc bars pos30 quintile n"] = a.groupby("qq").ex.agg(["mean", "size"])
    a["rq"] = pd.qcut(a.r30, 5, labels=False)
    out["all cc bars r30 quintile x coin"] = a.pivot_table(index="rq", columns="coin", values="ex", aggfunc="mean")
    # forecast vs r30 on short bars
    s = a[a.fc < 0]
    out["corr fc vs r30 on shorts"] = float(s[["fc", "r30"]].corr().iloc[0, 1]) if len(s) > 5 else np.nan
    out["spearman pos30 vs ex all cc bars (overlap)"] = stats.spearmanr(a.pos30, a.ex).correlation
    # by window, low pos30 half
    a["low"] = a.pos30 < 0.4
    out["window x low pos30"] = a.pivot_table(index="win", columns="low", values="ex", aggfunc=["mean", "size"])
    return out
