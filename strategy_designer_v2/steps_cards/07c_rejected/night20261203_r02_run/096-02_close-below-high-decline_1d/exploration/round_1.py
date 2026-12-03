def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"])
            base = rng.shift(1).rolling(30, min_periods=20).mean()
            b["us"] = (b["high"] - b["close"]) / base
            b["ls"] = (b["close"] - b["low"]) / base
            b["body"] = (b["close"] - b["open"]) / base
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["rng_rel"] = rng / base
            b["ret5d"] = b["close"] / b["close"].shift(5) - 1
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # coin mean h-return over all windows (grid)
    res = []
    for h in (1, 3, 5, 10):
        g = d[d["pos"] % h == 0].copy()
        cm = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(cm)
        gi = g[g["inreg"]].dropna(subset=["us", "ex"])
        for var in ("us", "ls", "body", "clv", "rng_rel"):
            s = stats.linregress(gi[var], gi["ex"])
            res.append({"h": h, "var": var, "n": len(gi), "slope": s.slope, "t": s.slope / s.stderr})
        gi = gi.dropna(subset=["ret5d"])
        s = stats.linregress(gi["ret5d"], gi["ex"])
        res.append({"h": h, "var": "ret5d", "n": len(gi), "slope": s.slope, "t": s.slope / s.stderr})
    out["slopes in regime"] = pd.DataFrame(res)
    # quintiles of upper shadow, h=3
    g = d[(d["pos"] % 3 == 0)].copy()
    cm = g.groupby("coin")["f3"].mean()
    g["ex"] = g["f3"] - g["coin"].map(cm)
    gi = g[g["inreg"]].dropna(subset=["us", "ex"]).copy()
    gi["q"] = pd.qcut(gi["us"], 5, labels=False)
    out["us quintile h3"] = gi.groupby("q").agg(n=("ex", "size"), us=("us", "mean"), ex=("ex", "mean"),
                                                 t=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    gi["qb"] = pd.qcut(gi["body"], 5, labels=False)
    out["body quintile h3"] = gi.groupby("qb").agg(n=("ex", "size"), body=("body", "mean"), ex=("ex", "mean"),
                                                   t=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    def sl(x):
        if len(x) < 10: return pd.Series({"n": len(x), "slope": np.nan, "t": np.nan})
        s = stats.linregress(x["us"], x["ex"])
        return pd.Series({"n": len(x), "slope": s.slope, "t": s.slope / s.stderr, "ex_mean": x["ex"].mean()})
    out["us slope by coin h3"] = gi.groupby("coin").apply(sl)
    out["us slope by window h3"] = gi.groupby("win").apply(sl)
    # interaction: upper shadow on up days vs down days
    gi["upday"] = gi["body"] > 0
    out["us slope by up/down day h3"] = gi.groupby("upday").apply(sl)
    # out-of-regime comparison
    go = g[~g["inreg"]].dropna(subset=["us", "ex"])
    s = stats.linregress(go["us"], go["ex"])
    out["out-of-regime us slope h3"] = pd.Series({"n": len(go), "slope": s.slope, "t": s.slope / s.stderr})
    out["regime share by coin"] = d.groupby("coin")["inreg"].agg(["mean", "sum"])
    return out
