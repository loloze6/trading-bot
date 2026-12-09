def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    drift = {}
    for H in (5, 10, 20):
        for coin, wins in bars.items():
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(allr) if allr else np.nan
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            tr = df["regime_trend"].values
            ag = df["regime_agitation"].values
            age = np.zeros(len(df)); cens = np.zeros(len(df), bool); run = 0; cflag = False
            for i in range(len(df)):
                if tr[i] == "falling":
                    if run == 0:
                        cflag = (i == 0)
                    run += 1
                else:
                    run = 0; cflag = False
                age[i] = run; cens[i] = cflag
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            absr = pd.Series(np.abs(r1)).rolling(30).mean().values
            rng5 = pd.Series(c).rolling(6).apply(lambda x: x.max() - x.min(), raw=True).values / c
            W = rng5 / absr
            ts = pd.to_datetime(df["timestamp"])
            for i in range(0, len(df), 5):
                if tr[i] != "falling":
                    continue
                rec = dict(coin=coin, w=w, wn=int(w[1:]), day=ts.iloc[i].normalize(), ag=ag[i],
                           age=age[i] + 20, cens=cens[i], W=W[i], grid10=(i % 10 == 0), grid20=(i % 20 == 0))
                for H in (5, 10, 20):
                    if i + H < len(c):
                        rec[f"x{H}"] = c[i + H] / c[i] - 1 - drift[(coin, H)]
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    def slope(g, xcol, ycol):
        s = g[["day", xcol, ycol]].dropna()
        if len(s) < 10:
            return pd.Series({"n": len(s), "days": 0, "slope": np.nan, "t_day": np.nan, "rho": np.nan})
        x = (s[xcol] - s[xcol].mean()) / s[xcol].std()
        y = s[ycol]
        b = (x * (y - y.mean())).sum() / (x ** 2).sum()
        e = y - y.mean() - b * x
        dd = (x * e).groupby(s["day"]).sum()
        se = np.sqrt((dd ** 2).sum()) / (x ** 2).sum()
        return pd.Series({"n": len(s), "days": s["day"].nunique(), "slope": b, "t_day": b / se,
                          "rho": stats.spearmanr(s[xcol], y).correlation})
    for H, gc in ((5, None), (10, "grid10"), (20, "grid20")):
        g = d if gc is None else d[d[gc]]
        out[f"W (5d range in usual moves) slope on x{H}, all"] = slope(g, "W", f"x{H}")
        out[f"W slope x{H} by agitation"] = g.groupby("ag").apply(lambda q: slope(q, "W", f"x{H}"))
        out[f"W slope x{H} by window half"] = g.groupby(g["wn"] <= 12).apply(lambda q: slope(q, "W", f"x{H}"))
    g5 = d
    out["W slope x5 by coin"] = g5.groupby("coin").apply(lambda q: slope(q, "W", "x5"))
    un = d[~d["cens"]]
    for H, gc in ((10, "grid10"), (20, "grid20")):
        g = un[un[gc]]
        out[f"age slope x{H} uncensored"] = slope(g, "age", f"x{H}")
        out[f"age slope x{H} uncensored by agitation"] = g.groupby("ag").apply(lambda q: slope(q, "age", f"x{H}"))
    return out
