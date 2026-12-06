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
            hh = b["high"].shift(1).rolling(20, min_periods=15).max()
            ll = b["low"].shift(1).rolling(20, min_periods=15).min()
            b["rp"] = (b["close"] - ll) / (hh - ll)
            b["rph"] = (b["high"] - ll) / (hh - ll)
            b["us_rng"] = (b["high"] - b["close"]) / (hh - ll)
            b["fallback"] = b["rph"] - b["rp"]
            b["failbo"] = ((b["high"] > hh) & (b["close"] < hh)).astype(float)
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            for h in (3, 5):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["pos"] = np.arange(len(b)); b["coin"] = coin; b["win"] = w
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for h in (3, 5):
        g = d[d["pos"] % h == 0].copy()
        cm = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(cm)
        gi = g[g["inreg"]]
        for var in ("rp", "us_rng", "fallback", "failbo", "ret20"):
            z = gi.dropna(subset=[var, "ex"])
            s = stats.linregress(z[var], z["ex"])
            res.append({"h": h, "set": "all", "var": var, "n": len(z), "slope": s.slope, "t": s.slope / s.stderr})
        z = gi.dropna(subset=["rp", "ex", "us"])
        zz = z[z["us"] > z["us"].median()]
        s = stats.linregress(zz["rp"], zz["ex"])
        res.append({"h": h, "set": "us>med", "var": "rp", "n": len(zz), "slope": s.slope, "t": s.slope / s.stderr})
        zz = z[z["rph"] > 0.7]
        s = stats.linregress(zz["fallback"], zz["ex"])
        res.append({"h": h, "set": "high>0.7 rng", "var": "fallback", "n": len(zz), "slope": s.slope, "t": s.slope / s.stderr})
        s = stats.linregress(zz["rp"], zz["ex"])
        res.append({"h": h, "set": "high>0.7 rng", "var": "rp", "n": len(zz), "slope": s.slope, "t": s.slope / s.stderr})
        # multivariate: rp and us together
        X = np.column_stack([np.ones(len(z)), z["rp"], z["us"]])
        beta, *_ = np.linalg.lstsq(X, z["ex"].values, rcond=None)
        r = z["ex"].values - X @ beta
        s2 = r @ r / (len(z) - 3); se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        res.append({"h": h, "set": "multi", "var": "rp|us", "n": len(z), "slope": beta[1], "t": beta[1] / se[1]})
        res.append({"h": h, "set": "multi", "var": "us|rp", "n": len(z), "slope": beta[2], "t": beta[2] / se[2]})
    out["slopes"] = pd.DataFrame(res)
    g = d[d["pos"] % 5 == 0].copy()
    cm = g.groupby("coin")["f5"].mean()
    g["ex"] = g["f5"] - g["coin"].map(cm)
    gi = g[g["inreg"]].dropna(subset=["rp", "ex"])
    def sl(x):
        if len(x) < 8: return pd.Series({"n": len(x), "slope": np.nan, "t": np.nan, "ex": x["ex"].mean()})
        s = stats.linregress(x["rp"], x["ex"])
        return pd.Series({"n": len(x), "slope": s.slope, "t": s.slope / s.stderr, "ex": x["ex"].mean()})
    out["rp slope h5 by coin"] = gi.groupby("coin").apply(sl)
    out["rp slope h5 by window"] = gi.groupby("win").apply(sl)
    gi = gi.copy(); gi["q"] = pd.qcut(gi["rp"], 3, labels=False)
    out["rp tercile h5"] = gi.groupby("q").agg(n=("ex", "size"), rp=("rp", "mean"), ex=("ex", "mean"),
        raw=("f5", "mean"), t=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    fb = g[g["inreg"]].dropna(subset=["ex"])
    out["failed breakout h5"] = fb.groupby("failbo").agg(n=("ex", "size"), ex=("ex", "mean"),
        t=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    return out
