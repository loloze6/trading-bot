def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allr.append((c / c.shift(1) - 1).dropna())
        mu = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r1 = c / c.shift(1) - 1
            mad = r1.abs().rolling(20, min_periods=15).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "s1": r1 / mad,
                "s3": (c / c.shift(3) - 1) / mad,
                "s10": (c / c.shift(10) - 1) / mad,
                "rng": (h - l) / c / mad,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "prev_s1": (r1 / mad).shift(1),
                "nr1": c.shift(-1) / c - 1 - mu,
                "nr3": (c.shift(-3) / c - 1) - 3 * mu,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek,
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "vol90": r1.rolling(90, min_periods=60).std(),
            })
            d["volrank"] = d["vol90"] / d["vol90"].rolling(365, min_periods=120).median()
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D["reg"]].dropna(subset=["s1", "nr1"])
    def g(df, key, col="nr1"):
        out = df.groupby(key, observed=True)[col].agg(["count", "mean", "std"])
        out["t"] = out["mean"] / (out["std"] / np.sqrt(out["count"]))
        out["mean"] *= 100
        return out[["count", "mean", "t"]].round(3)
    res = {}
    res["n_regime_bars"] = len(R)
    R = R.assign(s1b=pd.cut(R["s1"], [-99, -3, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 3, 99]))
    res["next1 by s1 bucket"] = g(R, "s1b")
    res["next3 by s1 bucket (every 3rd not enforced)"] = g(R, "s1b", "nr3")
    dn = R[R["s1"] < 0].copy()
    dn["clvb"] = pd.cut(dn["clv"], [0, 0.2, 0.4, 0.6, 0.8, 1.0], include_lowest=True)
    res["down days next1 by clv"] = g(dn, "clvb")
    dn["s3b"] = pd.qcut(dn["s3"], 5)
    res["down days next1 by s3 quint"] = g(dn, "s3b")
    dn["s10b"] = pd.qcut(dn["s10"], 5)
    res["down days next1 by s10 quint"] = g(dn, "s10b")
    dn["rngb"] = pd.qcut(dn["rng"], 5)
    res["down days next1 by range quint"] = g(dn, "rngb")
    dn["pb"] = pd.cut(dn["prev_s1"], [-99, -1, 0, 1, 99])
    res["down days next1 by prev day"] = g(dn, "pb")
    dn["vb"] = pd.qcut(dn["volrank"], 4)
    res["down days next1 by volrank"] = g(dn, "vb")
    up = R[R["s1"] > 0].copy()
    up["clvb"] = pd.cut(up["clv"], [0, 0.2, 0.4, 0.6, 0.8, 1.0], include_lowest=True)
    res["up days next1 by clv"] = g(up, "clvb")
    up["s10b"] = pd.qcut(up["s10"], 5)
    res["up days next1 by s10 quint"] = g(up, "s10b")
    res["all regime next1 by weekday"] = g(R, "wd")
    res["regime by coin"] = g(R, "coin")
    res["regime bars by window"] = R.groupby("win").size()
    return res
