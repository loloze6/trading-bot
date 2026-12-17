def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "hour": ts.dt.hour.values, "wd": ts.dt.weekday.values,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                               "alloc": b["postRebalance_current_allocation"].astype(float).values})
            r4 = c / c.shift(4) - 1
            r24 = c / c.shift(24) - 1
            df["z4"] = (r4 / r4.abs().rolling(720, min_periods=200).mean()).values
            df["z24"] = (r24 / r24.abs().rolling(720, min_periods=200).mean()).values
            hr = c.pct_change()
            df["vol24"] = hr.rolling(24).std().values
            df["vol720"] = hr.rolling(720, min_periods=200).std().values
            for h in (8, 24, 72):
                df[f"f{h}"] = (c.shift(-h) / c - 1).values
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    for h in (8, 24, 72):
        g = D[D.pos % h == 0]
        D[f"d{h}"] = np.nan
        drift = g.groupby("coin")[f"f{h}"].mean()
        D[f"e{h}"] = D[f"f{h}"] - D["coin"].map(drift)

    def summ(g, val):
        x = g[val].dropna()
        n = len(x)
        if n < 30: return pd.Series({"n": n, "mean%": np.nan, "t": np.nan})
        return pd.Series({"n": n, "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(n))})

    out = {}
    # reversal by size of 4h move, horizons 8/24/72
    for h in (8, 24, 72):
        g = D[(D.pos % h == 0)].dropna(subset=["z4", f"e{h}"]).copy()
        g["rev"] = -np.sign(g["z4"]) * g[f"e{h}"]
        g["bin"] = pd.cut(g["z4"].abs(), [0, 0.5, 1, 2, 3, 5, 100])
        out[f"rev after 4h move by |z4|, h{h}"] = g.groupby("bin").apply(lambda x: summ(x, "rev"))
    # 24h move size
    for h in (24, 72):
        g = D[(D.pos % h == 0)].dropna(subset=["z24", f"e{h}"]).copy()
        g["rev"] = -np.sign(g["z24"]) * g[f"e{h}"]
        g["bin"] = pd.cut(g["z24"].abs(), [0, 0.5, 1, 2, 3, 5, 100])
        out[f"rev after 24h move by |z24|, h{h}"] = g.groupby("bin").apply(lambda x: summ(x, "rev"))
    # 8h reversal by signal hour (use all bars per hour on 8-grid shifted: use hour grid with h=24 so each hour once/day)
    g = D.dropna(subset=["z4", "e8"]).copy()
    g = g[g.pos % 24 == g.hour % 24 - (g.hour % 24) + (g.pos % 24)]  # all
    g["rev"] = -np.sign(g["z4"]) * g["e8"] * (g["z4"].abs() > 1)
    g2 = g[(g.z4.abs() > 1)]
    # one case per day per hour: positions spaced by 24 -> keep one per (coin,win,day-block,hour) implicitly non-overlapping within hour
    out["rev8 after |z4|>1, by UTC hour (overlapping across hours)"] = g2.groupby("hour").apply(lambda x: summ(x, "rev"))
    # by regime, h24 after 24h moves
    g = D[(D.pos % 24 == 0)].dropna(subset=["z24", "e24"]).copy()
    g["rev"] = -np.sign(g["z24"]) * g["e24"]
    g = g[g.z24.abs() > 2]
    out["rev24 after |z24|>2 by regime"] = g.groupby(["trend", "agit"]).apply(lambda x: summ(x, "rev"))
    # vol ratio
    g = D[(D.pos % 24 == 0)].dropna(subset=["vol24", "vol720", "e24", "z24"]).copy()
    g["vr"] = pd.qcut(g.vol24 / g.vol720, 5)
    g["rev"] = -np.sign(g["z24"]) * g["e24"]
    out["rev24 by short/long vol ratio quintile"] = g.groupby("vr").apply(lambda x: summ(x, "rev"))
    # book daily by regime and weekday
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w
            dd.append(d)
    DD = pd.concat(dd)
    DD["wd"] = pd.to_datetime(DD["day"]).dt.weekday
    out["book daily by weekday"] = DD.groupby("wd").apply(lambda x: summ(x, "book_return"))
    out["book daily by window"] = DD.groupby("win").apply(lambda x: summ(x, "book_return"))
    return out
