def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            hi20 = h.rolling(20).max(); lo20 = l.rolling(20).min()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "fwd1": (c.shift(-1) / c - 1).values,
                "fwd10": (c.shift(-10) / c - 1).values,
                "ret1z": (r1 / vol20).values,
                "width": ((h - l) / c / vol20).values,
                "pos20": ((c - lo20) / (hi20 - lo20)).values,
                "ret20": (c / c.shift(20) - 1).values,
                "dist200": (c / c.rolling(200, min_periods=200).mean() - 1).values if len(b) >= 200 else np.nan,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday.values,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "pos": b["postRebalance_current_allocation"].values,
                "fc": b["forecast"].values,
                "i": np.arange(len(b)),
            })
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    df["dr1"] = df.groupby("coin")["fwd1"].transform("mean")
    df["ex1"] = df["fwd1"] - df["dr1"]
    g10 = df[df.i % 10 == 0].copy()
    g10["dr10"] = g10.groupby("coin")["fwd10"].transform("mean")
    g10["ex10"] = g10["fwd10"] - g10["dr10"]
    cc = df[(df.trend == "choppy") & (df.agit == "calm")]
    out["cc daily cases"] = len(cc.dropna(subset=["ex1"]))
    # weekday at 1-day horizon, choppy calm and all
    for name, s in [("cc", cc), ("all", df)]:
        g = s.dropna(subset=["ex1"]).groupby("wd")["ex1"].agg(["count", "mean", "std"])
        g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
        out[f"weekday 1d {name}"] = g
    # 1-day slopes in choppy calm
    res = []
    for v in ["ret1z", "width", "pos20", "ret20", "dist200"]:
        t = cc[[v, "ex1"]].dropna()
        if len(t) > 30:
            lr = stats.linregress(t[v], t["ex1"])
            res.append({"H": 1, "var": v, "n": len(t), "t": lr.slope / lr.stderr})
    c10 = g10[(g10.trend == "choppy") & (g10.agit == "calm")]
    for v in ["ret1z", "width", "pos20", "ret20", "dist200"]:
        t = c10[[v, "ex10"]].dropna()
        if len(t) > 20:
            lr = stats.linregress(t[v], t["ex10"])
            res.append({"H": 10, "var": v, "n": len(t), "t": lr.slope / lr.stderr})
    out["slopes cc"] = pd.DataFrame(res)
    # book: gain by forecast bins (held)
    held = cc[cc.pos > 0].dropna(subset=["fwd1"])
    held = held.assign(g=held.pos * held.fwd1)
    out["held coin-days cc"] = len(held)
    out["held gain mean bps"] = held.g.mean() * 1e4
    out["held gain t"] = held.g.mean() / (held.g.std() / np.sqrt(len(held)))
    out["held by coin"] = held.groupby("coin")["g"].agg(["count", "mean"])
    # cc ex1 by window grouped (does sign hold)
    out["cc ex1 by window"] = cc.dropna(subset=["ex1"]).groupby("win")["ex1"].agg(["count", "mean"])
    return out
