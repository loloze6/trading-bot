def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    fw = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            reg = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            lr = np.log(c)
            r1 = np.r_[np.nan, np.diff(lr)]
            vol20 = pd.Series(r1).rolling(20).std().values
            vol60 = pd.Series(r1).rolling(60).std().values
            z1 = r1 / vol20
            r5 = np.r_[np.full(5, np.nan), lr[5:] - lr[:-5]]
            z5 = r5 / (vol20 * np.sqrt(5))
            r10 = np.r_[np.full(10, np.nan), lr[10:] - lr[:-10]]
            z10 = r10 / (vol20 * np.sqrt(10))
            z5s = r5 / (vol60 * np.sqrt(5))
            fc = b["forecast"].values
            ts = pd.to_datetime(b["timestamp"])
            for h in [5, 10]:
                for t in range(0, n - h, h):
                    fw.append((coin, w, ts[t].year, ts[t].normalize(), h, reg[t], fc[t], z1[t], z5[t], z10[t], z5s[t], c[t + h] / c[t] - 1))
    F = pd.DataFrame(fw, columns=["coin", "w", "year", "day", "h", "reg", "fc", "z1", "z5", "z10", "z5s", "ret"])
    hd = F.groupby(["coin", "h"])["ret"].mean().rename("hd")
    F = F.join(hd, on=["coin", "h"])
    F["un"] = F.ret - F.hd
    Fr = F[F.reg]

    def cl_slope(x, v):
        x = x.dropna(subset=[v, "un"])
        X = np.c_[np.ones(len(x)), x[v].values]
        y = x.un.values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for _, idx in x.groupby("day").indices.items():
            s = (X[idx] * e[idx][:, None]).sum(0)
            S += np.outer(s, s)
        G = x.day.nunique(); N = len(x)
        V = XtXi @ S @ XtXi * G / max(G - 1, 1) * (N - 1) / (N - 2)
        return len(x), G, beta[1] * 100, beta[1] / np.sqrt(V[1, 1])

    res = []
    for h in [5, 10]:
        g = Fr[Fr.h == h]
        for v in ["fc", "z1", "z5", "z10", "z5s"]:
            n_, G, s, t = cl_slope(g, v)
            res.append((h, v, "all", n_, G, s, t))
            gp = g[g[v] > 0]
            n_, G, s, t = cl_slope(gp, v)
            res.append((h, v, "v>0", n_, G, s, t))
    out["clustered slopes in regime (slope % per unit, t)"] = pd.DataFrame(res, columns=["h", "var", "subset", "n", "days", "slope", "t"]).round(3)

    # same outside regime, for comparison
    res = []
    for h in [5, 10]:
        g = F[(F.h == h) & (~F.reg)]
        for v in ["z1", "z5"]:
            n_, G, s, t = cl_slope(g, v)
            res.append((h, v, n_, G, s, t))
    out["clustered slopes outside regime"] = pd.DataFrame(res, columns=["h", "var", "n", "days", "slope", "t"]).round(3)

    # by window/coin/year for z5 and z1 at h 5,10
    res = []
    for h in [5, 10]:
        g = Fr[Fr.h == h].dropna(subset=["z5", "z1"])
        for key in ["coin", "year"]:
            for k, x in g.groupby(key):
                if len(x) >= 6:
                    sl5 = stats.linregress(x.z5, x.un).slope * 100
                    sl1 = stats.linregress(x.z1, x.un).slope * 100
                    res.append((h, key, str(k), len(x), sl5, sl1))
    out["slopes by coin/year (z5, z1)"] = pd.DataFrame(res, columns=["h", "by", "k", "n", "z5slope", "z1slope"]).round(3)

    # quintile grading z5 at h10 and z1 at h5
    res = []
    for h, v in [(10, "z5"), (5, "z5"), (5, "z1"), (10, "z1")]:
        x = Fr[Fr.h == h].dropna(subset=[v])
        q = pd.qcut(x[v], 4, labels=False)
        for k in range(4):
            xx = x[q == k]
            res.append((h, v, k, len(xx), xx[v].mean(), xx.un.mean() * 100, xx.ret.mean() * 100))
    out["quartiles (un%, tot%)"] = pd.DataFrame(res, columns=["h", "v", "q", "n", "vmean", "un", "tot"]).round(3)

    # book concentration in trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t):
                tr.append(t.assign(coin=coin, w=w))
    T = pd.concat(tr)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades: n, sum net%, top5 sum, top10 sum, win share"] = pd.Series({"n": len(p), "sum": p.sum(), "top5": p.head(5).sum(), "top10": p.head(10).sum(), "win": (p > 0).mean()}).round(3)
    return out
