def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            r1 = c.pct_change()
            b["r1"] = r1
            b["ret10"] = c / c.shift(10) - 1
            b["ret3"] = c / c.shift(3) - 1
            b["ret20"] = c / c.shift(20) - 1
            down = (r1 < 0).astype(float)
            b["dvs"] = (v * down).rolling(10).sum() / v.rolling(10).sum()
            b["vol20"] = r1.rolling(20).std()
            b["volratio"] = v / v.rolling(20).mean()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (c - b["low"]) / rng
            b["rng_rel"] = (rng / c) / ((rng / c).rolling(20).mean())
            b["hi20"] = c / c.rolling(20).max() - 1
            b["r1z"] = r1 / b["vol20"]
            for h in (1, 3, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    # coin drift per horizon, all windows, non-overlapping
    for h in (1, 3, 10):
        g = df[df["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = -(df[f"f{h}"] - df["coin"].map(drift))  # short-side excess
    rc = df[df["rc"]]
    out["rc bars by coin"] = rc.groupby("coin").size()
    def tbl(feat, h, q=5):
        g = rc[(rc["pos"] % h == 0)].dropna(subset=[feat, f"x{h}"]).copy()
        g["bin"] = pd.qcut(g[feat], q, labels=False, duplicates="drop")
        def f(s):
            d = s.groupby(g.loc[s.index, "day"]).sum()
            n = len(s); m = s.mean()
            t = m / (s.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
            return pd.Series({"n": n, "mean%": 100 * m, "t": t})
        res = g.groupby("bin")[f"x{h}"].apply(f).unstack()
        res["featmean"] = g.groupby("bin")[feat].mean()
        rho, p = stats.spearmanr(g[feat], g[f"x{h}"])
        res.loc["rho", "mean%"] = rho; res.loc["rho", "t"] = p
        return res
    for feat in ["dvs", "ret10", "ret20", "ret3", "r1z", "clv", "volratio", "rng_rel", "hi20", "vol20"]:
        for h in (3, 10):
            out[f"{feat} h{h}"] = tbl(feat, h)
    g1 = rc.dropna(subset=["x1"])
    out["weekday x1"] = g1.groupby("wd")["x1"].agg(["count", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    out["year x10 grid"] = rc[rc["pos"] % 10 == 0].groupby("year")["x10"].agg(["count", "mean"])
    # book on largest gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; dd.append(d)
    dd = pd.concat(dd)
    out["book_return summary"] = dd["book_return"].describe()
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; tr.append(t)
    tr = pd.concat(tr)
    out["trades by coin"] = tr.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean", "median"])
    out["trades by entry_forecast quint"] = tr.groupby(pd.qcut(tr["entry_forecast"], 4, duplicates="drop"))["net_profit_loss_percent"].agg(["count", "mean"])
    return out
