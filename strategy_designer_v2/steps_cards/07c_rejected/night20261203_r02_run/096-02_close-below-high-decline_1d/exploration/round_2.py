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
            b["body"] = (b["close"] - b["open"]) / base
            b["push"] = (b["high"] - b["close"].shift(1)) / base
            b["net"] = (b["close"] - b["close"].shift(1)) / base
            hh = b["high"].shift(1).rolling(20, min_periods=15).max()
            ll = b["low"].shift(1).rolling(20, min_periods=15).min()
            b["rangepos_high"] = (b["high"] - ll) / (hh - ll)
            b["rangepos_close"] = (b["close"] - ll) / (hh - ll)
            b["overshoot"] = (b["high"] - hh) / base
            for h in (1, 3, 5):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    res = []; means = []
    for h in (1, 3, 5):
        g = d[d["pos"] % h == 0].copy()
        cm = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(cm)
        for lab, gg in (("in", g[g["inreg"]]), ("out", g[~g["inreg"]])):
            x = gg["ex"].dropna(); y = gg[f"f{h}"].dropna()
            means.append({"h": h, "set": lab, "n": len(x), "ex_mean": x.mean(),
                          "t_ex": x.mean() / x.std() * np.sqrt(len(x)), "raw_mean": y.mean(),
                          "t_raw": y.mean() / y.std() * np.sqrt(len(y))})
        gi = g[g["inreg"]]
        for var in ("push", "net", "rangepos_high", "rangepos_close", "overshoot", "body"):
            z = gi.dropna(subset=[var, "ex"])
            s = stats.linregress(z[var], z["ex"])
            res.append({"h": h, "var": var, "n": len(z), "slope": s.slope, "t": s.slope / s.stderr})
        # rejected push: upper shadow only on days whose high is in upper half of 20d range
        z = gi.dropna(subset=["us", "ex", "rangepos_high"])
        z = z[z["rangepos_high"] > 0.5]
        s = stats.linregress(z["us"], z["ex"])
        res.append({"h": h, "var": "us|high in top half", "n": len(z), "slope": s.slope, "t": s.slope / s.stderr})
        # push x rejection
        z = gi.dropna(subset=["us", "push", "ex"]).copy()
        z["px"] = z["push"].clip(lower=0) * z["us"]
        s = stats.linregress(z["px"], z["ex"])
        res.append({"h": h, "var": "push*us", "n": len(z), "slope": s.slope, "t": s.slope / s.stderr})
    out["in/out regime mean"] = pd.DataFrame(means)
    out["slopes in regime"] = pd.DataFrame(res)
    g = d[(d["pos"] % 3 == 0) & d["inreg"]].copy()
    cm = d[d["pos"] % 3 == 0].groupby("coin")["f3"].mean()
    g["ex"] = g["f3"] - g["coin"].map(cm)
    z = g.dropna(subset=["rangepos_close", "ex"]).copy()
    z["q"] = pd.qcut(z["rangepos_close"], 4, labels=False)
    out["close pos in 20d range quartile h3"] = z.groupby("q").agg(n=("ex", "size"), rp=("rangepos_close", "mean"),
        ex=("ex", "mean"), t=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    g1 = d[d["inreg"]].copy()
    cm1 = d.groupby("coin")["f1"].mean()
    g1["ex"] = g1["f1"] - g1["coin"].map(cm1)
    z = g1.dropna(subset=["push", "ex"]).copy()
    z["q"] = pd.qcut(z["push"], 4, labels=False)
    out["push quartile h1 (every day)"] = z.groupby("q").agg(n=("ex", "size"), push=("push", "mean"),
        us=("us", "mean"), ex=("ex", "mean"), t=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    return out
