import numpy as np, pandas as pd
from scipy import stats

def cl_t(x, y, day):
    # OLS slope t with SE clustered by day (CR1)
    df = pd.DataFrame({"x": x, "y": y, "d": day}).dropna()
    if len(df) < 10: return np.nan, len(df), df.d.nunique()
    X = np.c_[np.ones(len(df)), df.x.values]; Y = df.y.values
    XtXi = np.linalg.inv(X.T @ X); b = XtXi @ X.T @ Y; e = Y - X @ b
    meat = np.zeros((2, 2)); G = 0
    for _, idx in df.groupby("d").indices.items():
        s = X[idx].T @ e[idx]; meat += np.outer(s, s); G += 1
    n = len(df); k = 2
    V = XtXi @ meat @ XtXi * (G / (G - 1)) * ((n - 1) / (n - k))
    return b[1] / np.sqrt(V[1, 1]), n, G

def mean_t_day(y, day):
    df = pd.DataFrame({"y": y, "d": day}).dropna()
    s = df.groupby("d").y.sum(); n = df.d.nunique()
    m = df.y.mean()
    dev = (df.y - m).groupby(df.d).sum()
    se = np.sqrt((dev ** 2).sum()) / len(df)
    return m, m / se if se > 0 else np.nan, len(df), n

def explore(data):
    out = {}
    bars = data["bars"]
    G = []
    for coin in bars:
        # coin mean h-day return over all windows grid (drift), per h
        drift = {}
        for h in (3, 5, 10):
            rr = []
            for w, b in bars[coin].items():
                c = b["close"].values
                rr += [c[i + h] / c[i] - 1 for i in range(0, len(c) - h, h)]
            drift[h] = np.mean(rr)
        for w, b in bars[coin].items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(c)
            r = pd.Series(c).pct_change()
            vol30 = r.rolling(30).std().values
            ret5 = np.r_[[np.nan] * 5, c[5:] / c[:-5] - 1]
            raw5 = ret5 / (vol30 * np.sqrt(5))
            z1 = r.values / vol30
            ret3 = np.r_[[np.nan] * 3, c[3:] / c[:-3] - 1]
            raw3 = ret3 / (vol30 * np.sqrt(3))
            inreg = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            fc = b["forecast"].values
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").astype("int64").values
            for h in (3, 5, 10):
                for i in range(0, n - h, h):
                    if inreg[i]:
                        G.append((coin, int(w[1:]), h, c[i + h] / c[i] - 1 - drift[h], raw5[i], z1[i], raw3[i], fc[i], day[i]))
    G = pd.DataFrame(G, columns=["coin", "wn", "h", "dm", "raw5", "z1", "raw3", "fc", "day"])
    res = []
    for h, g in G.groupby("h"):
        for var in ("raw5", "z1", "raw3", "fc"):
            t, n, nd = cl_t(g[var], g.dm, g.day)
            res.append(dict(h=h, var=var, t_clustered=t, n=n, days=nd))
        gp = g[g.raw5 > 0]
        t, n, nd = cl_t(gp.raw5, gp.dm, gp.day)
        res.append(dict(h=h, var="raw5 | raw5>0", t_clustered=t, n=n, days=nd))
        gz = g[g.z1 > 0]
        t, n, nd = cl_t(gz.z1, gz.dm, gz.day)
        res.append(dict(h=h, var="z1 | z1>0", t_clustered=t, n=n, days=nd))
    out["slope t (clustered by day), unusual move on grid"] = pd.DataFrame(res)
    # tercile means of raw5 and z1 at 10 and 5 days, with day-clustered t of mean
    rows = []
    for h in (5, 10):
        g = G[G.h == h].dropna(subset=["raw5", "z1"]).copy()
        for var in ("raw5", "z1"):
            g["q"] = pd.qcut(g[var], 3, labels=["lo", "mid", "hi"])
            for q, gg in g.groupby("q"):
                m, t, n, nd = mean_t_day(gg.dm, gg.day)
                rows.append(dict(h=h, var=var, q=q, mean_pct=100 * m, t=t, n=n, days=nd, var_mean=gg[var].mean()))
    out["terciles: unusual move"] = pd.DataFrame(rows)
    # robustness by coin and by window half for raw5 at 10 and 5
    rows = []
    for h in (5, 10):
        g = G[G.h == h]
        for coin, gg in g.groupby("coin"):
            t, n, nd = cl_t(gg.raw5, gg.dm, gg.day)
            rows.append(dict(h=h, grp=coin, t=t, n=n))
        for lab, gg in (("w<=11", g[g.wn <= 11]), ("w>=12", g[g.wn >= 12])):
            t, n, nd = cl_t(gg.raw5, gg.dm, gg.day)
            rows.append(dict(h=h, grp=lab, t=t, n=n))
        for lab, gg in (("no BTC", g[g.coin != "BTCUSD"]),):
            t, n, nd = cl_t(gg.raw5, gg.dm, gg.day)
            rows.append(dict(h=h, grp=lab, t=t, n=n))
    out["raw5 slope t by coin / half"] = pd.DataFrame(rows)
    return out
