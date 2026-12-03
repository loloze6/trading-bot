def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(vals), np.std(vals, ddof=1))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sig = r.rolling(20).std()
            z5 = (c / c.shift(5) - 1) / (sig * np.sqrt(5))
            z1 = r / sig
            r20 = c / c.shift(20) - 1
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                fwd = c.values[idx + h] / c.values[idx] - 1
                m, s = drift[(coin, h)]
                for k, i in enumerate(idx):
                    if not rc.iloc[i] or np.isnan(z5.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, win=w, year=day.iloc[i].year, day=day.iloc[i], h=h,
                                     z5=z5.iloc[i], z1=z1.iloc[i], r20=r20.iloc[i],
                                     un=fwd[k] - m, std=(fwd[k] - m) / s))
    df = pd.DataFrame(rows)
    out = {}

    def clus_t(g, x):
        g = g.dropna(subset=[x, "un"])
        X = g[x] - g[x].mean()
        sl = (X * g["un"]).sum() / (X ** 2).sum()
        res = g["un"] - g["un"].mean() - sl * X
        sc = (X * res).groupby(g["day"]).sum()
        se = np.sqrt((sc ** 2).sum()) / (X ** 2).sum()
        return sl, sl / se, len(g)

    tab = []
    for h in H:
        g = df[df.h == h]
        for x in ["z5", "z1", "r20"]:
            sl, t, n = clus_t(g, x)
            tab.append(dict(h=h, x=x, slope=sl, t=t, n=n))
    out["slopes by horizon and signal"] = pd.DataFrame(tab)
    q = []
    for h in [3, 5, 10, 20]:
        g = df[df.h == h].copy()
        g["q"] = pd.qcut(g["z5"], 5, labels=False)
        a = g.groupby("q")["un"].agg(["mean", "count", "std"])
        a["t"] = a["mean"] / (a["std"] / np.sqrt(a["count"]))
        a["h"] = h
        a["z5mean"] = g.groupby("q")["z5"].mean()
        q.append(a.reset_index())
    out["z5 quintiles"] = pd.concat(q)
    g = df[df.h == 10].copy()
    g["q"] = pd.qcut(g["z1"], 5, labels=False)
    a = g.groupby("q")["un"].agg(["mean", "count"])
    a["z1mean"] = g.groupby("q")["z1"].mean()
    out["z1 quintiles h10"] = a
    bc = []
    for coin, gg in g.groupby("coin"):
        sl, t, n = clus_t(gg, "z5")
        bc.append(dict(coin=coin, slope=sl, t=t, n=n, meanun=gg.un.mean()))
    for y, gg in g.groupby("year"):
        if len(gg) > 10:
            sl, t, n = clus_t(gg, "z5")
            bc.append(dict(coin="Y%d" % y, slope=sl, t=t, n=n, meanun=gg.un.mean()))
    out["h10 z5 by coin/year"] = pd.DataFrame(bc)
    out["mean unusual by h"] = df.groupby("h")["un"].agg(["mean", "count"])
    return out
