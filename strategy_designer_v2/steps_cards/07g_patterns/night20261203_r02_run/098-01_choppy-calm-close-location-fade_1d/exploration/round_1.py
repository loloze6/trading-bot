def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            b["coin"] = coin; b["win"] = w
            b["r_next"] = c.shift(-1) / c - 1
            b["r_next3"] = c.shift(-3) / c - 1
            b["r1"] = c / c.shift(1) - 1
            b["r3p"] = c / c.shift(3) - 1
            b["r7p"] = c / c.shift(7) - 1
            b["r20p"] = c / c.shift(20) - 1
            rng = (h - l)
            b["cl"] = ((c - l) / rng).where(rng > 0)
            b["rngrel"] = (rng / c) / (rng / c).rolling(20, min_periods=10).mean()
            b["body"] = ((c - o) / rng).where(rng > 0)
            b["hi20pos"] = (c - l.rolling(20, min_periods=10).min()) / (h.rolling(20, min_periods=10).max() - l.rolling(20, min_periods=10).min())
            b["vol20"] = b["r1"].rolling(20, min_periods=10).std()
            b["z1"] = b["r1"] / b["vol20"].shift(1)
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos"] = b["postRebalance_current_allocation"]
            b["gain"] = b["pos"] * b["r_next"]
            b["i"] = np.arange(len(b))
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    allmean = df.groupby("coin")["r_next"].mean()
    df["ex"] = df["r_next"] - df["coin"].map(allmean)
    df["short_ex"] = -df["ex"]
    reg = df[(df.regime_trend == "choppy") & (df.regime_agitation == "calm")].dropna(subset=["r_next"])
    out = {}
    out["n regime bars by coin"] = reg.groupby("coin").size()
    def tab(col, q=5):
        d = reg.dropna(subset=[col]).copy()
        d["b"] = pd.qcut(d[col].rank(method="first"), q, labels=False)
        g = d.groupby("b")["short_ex"]
        t = g.mean() / (g.std() / np.sqrt(g.count()))
        return pd.DataFrame({"lo": d.groupby("b")[col].min(), "hi": d.groupby("b")[col].max(), "short_ex_mean": g.mean(), "t": t, "n": g.count()})
    for col in ["cl", "r1", "z1", "r3p", "r7p", "r20p", "rngrel", "body", "hi20pos", "vol20"]:
        out["q5 " + col] = tab(col)
    g = reg.groupby("wd")["short_ex"]
    out["weekday"] = pd.DataFrame({"m": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.count())), "n": g.count()})
    g = reg.groupby("yr")["short_ex"]
    out["year"] = pd.DataFrame({"m": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.count())), "n": g.count()})
    # 3-day non-overlapping
    r3 = reg[(reg.i % 3 == 0)].dropna(subset=["r_next3"]).copy()
    for col in ["r7p", "r20p", "hi20pos", "z1"]:
        d = r3.dropna(subset=[col]).copy()
        d["b"] = pd.qcut(d[col].rank(method="first"), 3, labels=False)
        d["s3"] = -(d["r_next3"] - 3 * d["coin"].map(allmean))
        g = d.groupby("b")["s3"]
        out["3d tercile " + col] = pd.DataFrame({"m": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.count())), "n": g.count()})
    out["book gain by coin"] = reg.groupby("coin")["gain"].agg(["mean", "count"])
    out["reg short_ex overall"] = pd.Series({"mean": reg.short_ex.mean(), "t": reg.short_ex.mean() / (reg.short_ex.std() / np.sqrt(len(reg))), "n": len(reg)})
    return out
