def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            o = b["open"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            b["fwd3"] = c.shift(-3) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["r1"] = c / c.shift(1) - 1
            b["r5"] = c / c.shift(5) - 1
            b["r10"] = c / c.shift(10) - 1
            b["r20"] = c / c.shift(20) - 1
            b["near30"] = c / c.rolling(30, min_periods=20).max() - 1
            b["near30low"] = c / c.rolling(30, min_periods=20).min() - 1
            b["body"] = (c - o) / o
            rng = (h - l).replace(0, np.nan)
            b["clv"] = (c - l) / rng
            b["range"] = (h - l) / c
            b["vol20"] = b["r1"].rolling(20, min_periods=10).std()
            b["rangez"] = b["range"] / b["range"].rolling(20, min_periods=10).mean()
            b["volz"] = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["grid"] = (np.arange(len(b)) % 3) == 0
            b["coin"] = coin; b["win"] = w
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    # drift per coin: mean fwd3 on grid all windows
    g = d[d["grid"] & d["fwd3"].notna()]
    drift = g.groupby("coin")["fwd3"].mean()
    d["adj3"] = d["fwd3"] - d["coin"].map(drift)
    s = d[d["grid"] & d["fa"] & d["adj3"].notna()].copy()
    out = {}
    out["n_fa_grid"] = len(s)
    out["fa_mean_adj3"] = float(s["adj3"].mean())
    out["fa_by_coin"] = s.groupby("coin")["adj3"].agg(["count", "mean"])
    def quint(col, q=5):
        x = s[[col, "adj3"]].dropna()
        x["q"] = pd.qcut(x[col].rank(method="first"), q, labels=False)
        r = x.groupby("q").agg(n=("adj3", "size"), lo=(col, "min"), hi=(col, "max"), mean=("adj3", "mean"), sd=("adj3", "std"))
        r["t"] = r["mean"] / (r["sd"] / np.sqrt(r["n"]))
        sp = stats.spearmanr(x[col], x["adj3"])
        r.loc["spearman", "mean"] = sp.correlation; r.loc["spearman", "t"] = sp.pvalue
        return r
    for col in ["near30", "near30low", "r1", "r5", "r10", "r20", "body", "clv", "rangez", "volz", "vol20"]:
        out["q_" + col] = quint(col)
    out["by_wd"] = s.groupby("wd")["adj3"].agg(["count", "mean"])
    out["by_year"] = s.groupby("yr")["adj3"].agg(["count", "mean"])
    out["updown_near"] = s.assign(up=s["body"] > 0, nq=pd.qcut(s["near30"].rank(method="first"), 3, labels=False)).groupby(["up", "nq"])["adj3"].agg(["count", "mean"])
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["win"] = w; dd.append(x)
    dd = pd.concat(dd)
    out["book_by_coin"] = dd.groupby("coin")["book_return"].agg(["count", "mean", "std"])
    return out
