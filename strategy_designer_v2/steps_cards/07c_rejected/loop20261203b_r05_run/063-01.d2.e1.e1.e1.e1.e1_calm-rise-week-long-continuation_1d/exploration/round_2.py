def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        dr = {}
        for h in [5, 10]:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            dr[h] = np.mean(vals)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sig = r.rolling(20).std()
            z5 = (c / c.shift(5) - 1) / (sig * np.sqrt(5))
            z1 = r / sig
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in [5, 10]:
                for off in range(h):
                    idx = np.arange(off, len(c) - h, h)
                    fwd = c.values[idx + h] / c.values[idx] - 1
                    for k, i in enumerate(idx):
                        if not rc.iloc[i] or np.isnan(z5.iloc[i]):
                            continue
                        rows.append(dict(coin=coin, win=w, year=day.iloc[i].year, day=day.iloc[i], h=h, off=off,
                                         z5=z5.iloc[i], z1=z1.iloc[i], un=fwd[k] - dr[h]))
    df = pd.DataFrame(rows)
    out = {}

    def clus_t(g, x):
        g = g.dropna(subset=[x, "un"])
        if len(g) < 5:
            return np.nan, np.nan, len(g)
        X = g[x] - g[x].mean()
        sl = (X * g["un"]).sum() / (X ** 2).sum()
        res = g["un"] - g["un"].mean() - sl * X
        sc = (X * res).groupby(g["day"]).sum()
        se = np.sqrt((sc ** 2).sum()) / (X ** 2).sum()
        return sl, sl / se, len(g)

    tab = []
    for (h, off), g in df.groupby(["h", "off"]):
        for x in ["z5", "z1"]:
            sl, t, n = clus_t(g, x)
            tab.append(dict(h=h, off=off, x=x, slope=sl, t=t, n=n))
    T = pd.DataFrame(tab)
    out["slope t across grid offsets"] = T.groupby(["h", "x"])["t"].agg(["mean", "min", "max", "count"])
    out["slope across offsets"] = T.groupby(["h", "x"])["slope"].mean()
    # positive side only, per offset mean
    pos = []
    for (h, off), g in df.groupby(["h", "off"]):
        gp = g[g.z5 > 0]
        sl, t, n = clus_t(gp, "z5")
        top = g[g.z5 > g.z5.quantile(0.8)]
        pos.append(dict(h=h, off=off, slope_pos=sl, t_pos=t, n_pos=n, top_mean=top.un.mean(), rest_mean=g[g.z5 <= g.z5.quantile(0.8)].un.mean()))
    P = pd.DataFrame(pos)
    out["positive side & top quintile across offsets"] = P.groupby("h")[["slope_pos", "t_pos", "n_pos", "top_mean", "rest_mean"]].mean()
    # by coin and by year, h10 all offsets pooled (overlapping, slopes only)
    g = df[df.h == 10]
    bc = []
    for coin, gg in g.groupby("coin"):
        X = gg.z5 - gg.z5.mean()
        top = gg[gg.z5 > 1]
        bc.append(dict(coin=coin, slope=(X * gg.un).sum() / (X ** 2).sum(), n=len(gg),
                       top_mean=top.un.mean(), n_top=len(top), low_mean=gg[gg.z5 <= 1].un.mean()))
    for y, gg in g.groupby("year"):
        X = gg.z5 - gg.z5.mean()
        top = gg[gg.z5 > 1]
        bc.append(dict(coin="Y%d" % y, slope=(X * gg.un).sum() / (X ** 2).sum(), n=len(gg),
                       top_mean=top.un.mean(), n_top=len(top), low_mean=gg[gg.z5 <= 1].un.mean()))
    out["h10 overlapping by coin/year (z5>1 vs rest)"] = pd.DataFrame(bc)
    # distinct days in rising calm per coin
    out["rising calm days per coin"] = df[(df.h == 5) & (df.off == 0)].groupby("coin").size() * 5
    return out
