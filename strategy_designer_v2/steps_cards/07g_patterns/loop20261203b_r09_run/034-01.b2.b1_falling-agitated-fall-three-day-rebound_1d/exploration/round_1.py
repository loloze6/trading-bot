def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    coinmean = {}
    for coin, wins in data["bars"].items():
        allf = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            fwd = c.shift(-H) / c - 1
            g = b.index[(b.index % H == 0)]
            allf.append(fwd.loc[g].dropna())
        coinmean[coin] = pd.concat(allf).mean() if allf else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "z1": r1 / sd,
                "z3": (c / c.shift(3) - 1) / (sd * np.sqrt(3)),
                "z10": (c / c.shift(10) - 1) / (sd * np.sqrt(10)),
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "rng": (h - l) / c / sd,
                "vol": b["volume"].astype(float) / b["volume"].astype(float).rolling(20, min_periods=10).mean(),
                "dd20": c / c.rolling(20, min_periods=10).max() - 1,
                "fwd": (c.shift(-H) / c - 1) - coinmean[coin],
                "fwd1": c.shift(-1) / c - 1,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "grid": (b.index % H == 0),
            })
            df["dd20s"] = df["dd20"] / sd
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["day"] = d["ts"].dt.floor("D")
    g = d[d["fa"] & d["grid"]].dropna(subset=["fwd", "z1"])
    out = {"n grid FA cases": len(g), "n FA bars": int(d["fa"].sum())}
    def slope_t(x, y, day):
        m = pd.DataFrame({"x": x, "y": y, "day": day}).dropna()
        if len(m) < 30: return (np.nan, np.nan, len(m))
        xc = m.x - m.x.mean(); b_ = (xc * (m.y - m.y.mean())).sum() / (xc**2).sum()
        e = m.y - m.y.mean() - b_ * xc
        s = (xc * e).groupby(m.day).sum()
        se = np.sqrt((s**2).sum() * len(s) / (len(s) - 1)) / (xc**2).sum()
        return (b_, b_ / se, len(m))
    feats = ["z1", "z3", "z10", "clv", "rng", "vol", "dd20s"]
    res = {}
    for f in feats:
        res[f] = slope_t(g[f], g["fwd"], g["day"])
    out["slope fwd3 on feature, FA grid"] = pd.DataFrame(res, index=["slope", "t", "n"]).T
    tab = {}
    for f in feats:
        q = pd.qcut(g[f], 5, labels=False, duplicates="drop")
        tab[f] = g.groupby(q)["fwd"].mean() * 100
    out["fwd3 excess % by feature quintile, FA"] = pd.DataFrame(tab)
    # non-FA comparison for z1, z3, clv
    ng = d[(~d["fa"]) & d["grid"] & (d["regime_trend"] if False else True)].dropna(subset=["fwd", "z1"]) if False else d[(~d["fa"]) & d["grid"]].dropna(subset=["fwd","z1"])
    out["slope outside FA"] = pd.DataFrame({f: slope_t(ng[f], ng["fwd"], ng["day"]) for f in ["z1","z3","z10","clv","dd20s"]}, index=["slope","t","n"]).T
    # weekday in FA, next-day return
    fa = d[d["fa"]].dropna(subset=["fwd1"])
    wk = fa.groupby(fa["ts"].dt.weekday)["fwd1"].agg(["mean", "count", "std"])
    wk["t"] = wk["mean"] / (wk["std"] / np.sqrt(wk["count"]))
    out["FA next-day return by weekday"] = wk
    out["FA grid cases by coin"] = g.groupby("coin")["fwd"].agg(["mean", "count"])
    # book daily on FA days: biggest days
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["win"] = w; dd.append(x)
    dd = pd.concat(dd)
    out["book return mean by window"] = dd.groupby("win")["book_return"].agg(["mean", "count"])
    return out
