def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            z2 = (c / c.shift(2) - 1) / sd30
            z5 = (c / c.shift(5) - 1) / sd30
            z20 = (c / c.shift(20) - 1) / sd30
            for h in (5, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({
                    "coin": coin, "w": w, "h": h,
                    "z2": z2.iloc[idx].values, "z5": z5.iloc[idx].values,
                    "z20": z20.iloc[idx].values,
                    "fwd": fwd.iloc[idx].values, "sd": sd30.iloc[idx].values,
                    "reg": (b["regime_trend"].astype(str) + "_" +
                            b["regime_agitation"].astype(str)).iloc[idx].values,
                    "wd": pd.to_datetime(b["timestamp"]).dt.weekday.iloc[idx].values,
                    "year": pd.to_datetime(b["timestamp"]).dt.year.iloc[idx].values,
                })
                rows.append(d)
    df = pd.concat(rows).dropna(subset=["fwd", "z2"])
    # excess over the coin's mean on the same grid
    df["ex"] = df["fwd"] - df.groupby(["coin", "h"])["fwd"].transform("mean")

    out = {}

    def summ(g):
        n = len(g); m = g["ex"].mean(); s = g["ex"].std()
        return pd.Series({"n": n, "mean_ex": m,
                          "t": m / (s / np.sqrt(n)) if n > 2 and s > 0 else np.nan})

    def slope(g, x):
        g = g.dropna(subset=[x])
        if len(g) < 10:
            return pd.Series({"n": len(g), "slope": np.nan, "t": np.nan})
        res = stats.linregress(g[x], g["ex"])
        return pd.Series({"n": len(g), "slope": res.slope, "t": res.slope / res.stderr})

    d10 = df[df.h == 10].copy()
    d5 = df[df.h == 5].copy()
    d10["z2sign"] = np.where(d10["z2"] > 0, "up", "down")
    out["h10 by regime x z2 sign"] = d10.groupby(["reg", "z2sign"]).apply(summ)
    out["h10 slope ex~z2 by regime"] = d10.groupby("reg").apply(lambda g: slope(g, "z2"))
    out["h10 slope ex~z20 by regime"] = d10.groupby("reg").apply(lambda g: slope(g, "z20"))
    out["h5 slope ex~z2 by regime"] = d5.groupby("reg").apply(lambda g: slope(g, "z2"))
    out["h5 slope ex~z5 by regime"] = d5.groupby("reg").apply(lambda g: slope(g, "z5"))

    ca = d10[d10.reg == "choppy_agitated"].copy()
    ca["q"] = pd.qcut(ca["z2"], 5, labels=False, duplicates="drop")
    out["choppy agitated h10 by z2 quintile"] = ca.groupby("q").apply(summ)

    # weekday effect on daily coin returns
    dd = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            x = d.copy()
            x["wd"] = pd.to_datetime(x["day"]).dt.weekday
            dd.append(x[["wd", "coin_return", "book_return"]])
    dd = pd.concat(dd).dropna()
    out["daily coin return by weekday"] = dd.groupby("wd")["coin_return"].agg(
        ["count", "mean",
         lambda s: s.mean() / (s.std() / np.sqrt(len(s)))])

    # trades
    tr = []
    for coin, ws in data["trades"].items():
        for w, t in ws.items():
            if len(t):
                tt = t.copy(); tt["coin"] = coin; tt["w"] = w; tr.append(tt)
    if tr:
        tr = pd.concat(tr)
        out["trades by side"] = tr.groupby("side")["net_profit_loss_percent"].agg(
            ["count", "mean", "median"])
        tr["fq"] = pd.qcut(tr["entry_forecast"].rank(method="first"), 4, labels=False)
        out["trades by entry forecast quartile"] = tr.groupby("fq").agg(
            n=("net_profit_loss_percent", "count"),
            mean=("net_profit_loss_percent", "mean"),
            fc=("entry_forecast", "mean"))
        out["trades by coin"] = tr.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean"])
    return out
