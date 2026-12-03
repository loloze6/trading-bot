def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            mad = r1.abs().rolling(20, min_periods=15).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "r1": r1, "sc": r1 / mad,
                "cl": (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "rng": (b["high"] - b["low"]) / c / mad,
                "r3p": c / c.shift(3) - 1, "r10p": c / c.shift(10) - 1,
                "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1, "f5": c.shift(-5) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
                "bv": b["postRebalance_total_value"].astype(float),
            })
            df["bret"] = df["bv"].shift(-1) / df["bv"] - 1
            df["sc3"] = df["r3p"] / (mad * np.sqrt(3))
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # coin means for excess, on full grid of h
    for h, col in [(1, "f1"), (3, "f3"), (5, "f5")]:
        g = d[d["pos"] % h == 0]
        m = g.groupby("coin")[col].mean()
        d["x" + col] = d[col] - d["coin"].map(m)
    ca = d[(d.trend == "choppy") & (d.agit == "agitated")].copy()
    out["n_choppy_agitated_bars"] = len(ca)

    def tab(df, key, q=5, h=1):
        col = "xf%d" % h
        g = df[df["pos"] % h == 0].dropna(subset=[key, col]).copy()
        g["bin"] = pd.qcut(g[key], q, labels=False, duplicates="drop")
        t = g.groupby("bin").agg(lo=(key, "min"), hi=(key, "max"), n=(col, "size"), mean=(col, "mean"), sd=(col, "std"))
        t["t"] = t["mean"] / (t["sd"] / np.sqrt(t["n"]))
        return t.drop(columns="sd").round(4)

    out["CA sc quint -> xf1"] = tab(ca, "sc", 5, 1)
    out["CA sc quint -> xf3"] = tab(ca, "sc", 5, 3)
    out["CA cl quint -> xf1"] = tab(ca, "cl", 5, 1)
    out["CA rng quint -> xf1"] = tab(ca, "rng", 5, 1)
    out["CA sc3 quint -> xf3"] = tab(ca, "sc3", 5, 3)
    out["CA r10p quint -> xf3"] = tab(ca, "r10p", 5, 3)
    g = ca.dropna(subset=["xf1"])
    out["CA weekday xf1"] = g.groupby("wd")["xf1"].agg(["size", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))]).round(4)
    # down days: sc<0 split by close location
    dn = ca[ca.sc < -1]
    out["CA sc<-1 by cl half xf1"] = dn.dropna(subset=["xf1"]).groupby(dn["cl"] > 0.5)["xf1"].agg(["size", "mean", "std"]).round(4)
    up = ca[ca.sc > 1]
    out["CA sc>1 by cl half xf1"] = up.dropna(subset=["xf1"]).groupby(up["cl"] > 0.5)["xf1"].agg(["size", "mean", "std"]).round(4)
    # book: daily returns when in position vs flat, by sc bin of entry day
    inpos = ca[ca.alloc > 0]
    out["book in pos by window: mean bret, n"] = inpos.groupby("win")["bret"].agg(["size", "mean"]).round(4)
    out["by year CA xf1 for sc<-1.5"] = ca[ca.sc < -1.5].groupby(ca["win"])["xf1"].agg(["size", "mean"]).round(4)
    return out
