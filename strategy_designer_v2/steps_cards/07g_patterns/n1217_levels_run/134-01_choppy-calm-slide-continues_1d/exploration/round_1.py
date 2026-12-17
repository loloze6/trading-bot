def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    rows1 = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r20 = c / c.shift(20) - 1
            r5 = c / c.shift(5) - 1
            r1 = c / c.shift(1) - 1
            vol20 = r1.rolling(20).std()
            f10 = c.shift(-10) / c - 1
            f5 = c.shift(-5) / c - 1
            f3 = c.shift(-3) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            reg = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            for i in range(0, len(b), 10):
                rows.append(dict(coin=coin, w=w, reg=reg[i], trend=b["regime_trend"][i], agit=b["regime_agitation"][i],
                                 r20=r20[i], r5=r5[i], vol=vol20[i], f10=f10[i], fc=b["forecast"][i], day=ts[i].normalize()))
            for i in range(0, len(b), 3):
                rows1.append(dict(coin=coin, w=w, reg=reg[i], r1=r1[i], r5=r5[i], vol=vol20[i], f3=f3[i],
                                  wd=ts[i].dayofweek, day=ts[i].normalize()))
    g = pd.DataFrame(rows).dropna(subset=["f10"])
    drift = g.groupby("coin")["f10"].mean()
    g["ex"] = g["f10"] - g["coin"].map(drift)
    g3 = pd.DataFrame(rows1).dropna(subset=["f3"])
    d3 = g3.groupby("coin")["f3"].mean()
    g3["ex"] = g3["f3"] - g3["coin"].map(d3)

    def summ(df, col, by):
        o = df.groupby(by)[col].agg(["mean", "count", "std"])
        o["t"] = o["mean"] / (o["std"] / np.sqrt(o["count"]))
        return o.drop(columns="std").round(4)

    out = {}
    gg = g.dropna(subset=["r20"]).copy()
    gg["r20sign"] = np.where(gg["r20"] < 0, "down", "up")
    gg["r20q"] = gg.groupby("coin")["r20"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["10d excess by regime x r20 sign"] = summ(gg, "ex", ["reg", "r20sign"])
    out["10d excess by r20 quintile (all)"] = summ(gg, "ex", "r20q")
    out["10d excess by trend x r20 quintile"] = summ(gg[gg.trend != "unknown"], "ex", ["trend", "r20q"])
    out["10d excess by agitation x r20 quintile"] = summ(gg[gg.agit != "unknown"], "ex", ["agit", "r20q"])
    # correlation r20 vs ex per regime
    cr = []
    for k, s in gg.groupby("reg"):
        if len(s) > 15:
            rr, p = stats.spearmanr(s["r20"], s["ex"])
            cr.append(dict(reg=k, n=len(s), rho=rr, p=p))
    out["spearman r20 vs 10d excess by regime"] = pd.DataFrame(cr).round(4)
    gv = gg.dropna(subset=["vol"]).copy()
    gv["volq"] = gv.groupby("coin")["vol"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
    out["10d excess by vol tercile"] = summ(gv, "ex", "volq")
    h = g3.dropna(subset=["r1", "vol"]).copy()
    h["z1"] = h["r1"] / h["vol"]
    h["z1b"] = pd.cut(h["z1"], [-99, -2, -1, 0, 1, 2, 99])
    out["3d excess after 1d move z"] = summ(h, "ex", "z1b")
    out["3d excess by weekday"] = summ(g3, "ex", "wd")
    out["3d excess by regime"] = summ(g3, "ex", "reg")
    # book: daily returns by regime of day
    dd = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.copy()
            b["v"] = b["postRebalance_total_value"].astype(float)
            b["br"] = b["v"].pct_change()
            b["alloc"] = b["postRebalance_current_allocation"].shift(1)
            b["cr"] = b["close"].astype(float).pct_change()
            b["reg"] = (b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)).shift(1)
            dd.append(b[["br", "alloc", "cr", "reg"]].assign(coin=coin))
    dd = pd.concat(dd).dropna()
    act = dd[dd["alloc"].abs() > 1e-6]
    out["book active days: n, mean ret, mean coin ret"] = pd.DataFrame(
        {"n": [len(act)], "book_mean": [act["br"].mean()], "coin_mean": [act["cr"].mean()],
         "t_book": [act["br"].mean() / act["br"].std() * np.sqrt(len(act))]}).round(5)
    out["book active by coin"] = act.groupby("coin")["br"].agg(["mean", "count"]).round(5)
    return out
