def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            allr.append(c.pct_change())
        drift = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(20, min_periods=15).std()
            z = r / vol
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "z": z, "z2": r.rolling(2).sum() / vol, "vol": vol,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "day": ts.dt.floor("D"), "wd": ts.dt.weekday, "year": ts.dt.year,
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "drift": drift,
            })
            for h in (1, 3, 5):
                df[f"f{h}"] = c.shift(-h) / c - 1 - drift * h
            df["volrank"] = vol.rank(pct=True)
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    bins = [-np.inf, -2, -1, -0.5, 0, 0.5, 1, 2, np.inf]
    D["zb"] = pd.cut(D["z"], bins)

    def stat(g, col="f1"):
        g = g.dropna(subset=[col])
        if len(g) < 5: return pd.Series({"n": len(g), "mean%": np.nan, "t": np.nan})
        s = g.groupby("day")[col].sum()
        m = g[col].mean()
        t = s.sum() / np.sqrt((s ** 2).sum()) if (s ** 2).sum() > 0 else np.nan
        return pd.Series({"n": len(g), "days": s.size, "mean%": 100 * m, "t": t})

    out = {}
    out["next1 by z bucket and trend"] = D.groupby(["trend", "zb"], observed=True).apply(stat).round(3)
    ch = D[D.trend == "choppy"]
    out["choppy next1 by z bucket and agitation"] = ch.groupby(["agit", "zb"], observed=True).apply(stat).round(3)
    # multi-day, grid
    res = {}
    for h in (3, 5):
        g = D[(D.pos % h) == 0]
        res[h] = g.groupby(["trend", "zb"], observed=True).apply(lambda x: stat(x, f"f{h}")).round(3)
    out["f3 grid by trend z"] = res[3]
    out["f5 grid by trend z"] = res[5]
    out["choppy next1 weekday"] = ch.groupby("wd").apply(stat).round(3)
    out["choppy down days by year"] = ch[ch.z < -1].groupby("year").apply(stat).round(3)
    out["choppy up days >1 by year"] = ch[ch.z > 1].groupby("year").apply(stat).round(3)
    # book: largest daily gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["w"] = w; dd.append(d)
    DD = pd.concat(dd)
    out["book daily: share of days book_return!=0"] = float((DD.book_return.fillna(0).abs() > 1e-9).mean())
    return out
