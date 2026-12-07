def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            b["ret1"] = c.shift(-1) / c - 1
            b["pos"] = b["postRebalance_current_allocation"].astype(float).fillna(0)
            b["gain"] = b["pos"] * b["ret1"]
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["inreg"] = reg
            grp = (reg != reg.shift()).cumsum()
            b["age"] = reg.groupby(grp).cumsum().where(reg, 0)
            b["runid"] = grp
            for h in (5, 10, 20):
                b[f"fwd{h}"] = c.shift(-h) / c - 1
            b["dd60"] = c / c.rolling(60, min_periods=20).max() - 1
            b["ma200gap"] = c / c.rolling(200, min_periods=200).mean() - 1
            b["low20age"] = c.rolling(20, min_periods=5).apply(lambda x: len(x) - 1 - np.argmin(x), raw=True)
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            b["fc"] = b["forecast"].astype(float)
            rows.append(b[["coin","win","i","inreg","age","runid","pos","gain","ret1","fwd5","fwd10","fwd20",
                           "dd60","ma200gap","low20age","fc"]])
    df = pd.concat(rows, ignore_index=True)
    drift = {h: df.groupby("coin")[f"fwd{h}"].mean() for h in (5, 10, 20)}
    mean1 = df.groupby("coin")["ret1"].mean()
    r = df[df["inreg"] & df["ret1"].notna()].copy()
    r["ex1"] = r["ret1"] - r["coin"].map(mean1)
    # periods of the regime: count and per-run returns
    runs = r.groupby(["coin","win","runid"]).agg(len_=("age","max"), sumret=("ret1","sum"), sumgain=("gain","sum"))
    out["regime runs"] = runs.reset_index(drop=True).describe().T
    # forecast (true age) buckets vs next-day excess, and by excluding w17
    r["fcb"] = pd.cut(r["fc"], [-0.1, 0.01, 5, 10, 15, 20.1])
    out["by forecast bucket"] = r.groupby("fcb", observed=True).agg(n=("ex1","size"), ex1_bps=("ex1", lambda x: x.mean()*1e4),
        fwd5=("fwd5","mean"), gain_bps=("gain", lambda x: x.mean()*1e4), pos=("pos","mean"))
    nr = r[r["win"] != "w17"]
    out["book without w17"] = pd.Series({"n": len(nr), "gain_bps": nr["gain"].mean()*1e4,
        "hold_bps": nr["ret1"].mean()*1e4, "ex1_bps": nr["ex1"].mean()*1e4,
        "t gain": stats.ttest_1samp(nr["gain"], 0).statistic})
    # grid regressions on true-age forecast, depth, gap; by w17 in/out
    res = {}
    for h in (5, 10, 20):
        g = r[(r["i"] % h == 0)].dropna(subset=[f"fwd{h}"]).copy()
        g["ex"] = g[f"fwd{h}"] - g["coin"].map(drift[h])
        for lab, gg0 in [("all", g), ("no w17", g[g["win"] != "w17"]), ("w17", g[g["win"] == "w17"])]:
            for col in ["age", "fc", "dd60", "ma200gap", "low20age"]:
                gg = gg0.dropna(subset=[col])
                if len(gg) > 8 and gg[col].std() > 0:
                    lr = stats.linregress(gg[col], gg["ex"])
                    res[(h, lab, col)] = {"n": len(gg), "slope": lr.slope, "t": lr.slope/lr.stderr,
                                          "mean_ex": gg["ex"].mean(), "t_mean": stats.ttest_1samp(gg["ex"], 0).statistic}
    out["grid regressions"] = pd.DataFrame(res).T
    # two-variable on 5-day grid: age and dd60
    g = r[(r["i"] % 5 == 0)].dropna(subset=["fwd5", "dd60"]).copy()
    g["ex"] = g["fwd5"] - g["coin"].map(drift[5])
    X = np.column_stack([np.ones(len(g)), g["age"], g["dd60"]])
    beta, *_ = np.linalg.lstsq(X, g["ex"].values, rcond=None)
    resid = g["ex"].values - X @ beta
    s2 = resid @ resid / (len(g) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["5d age + dd60"] = pd.DataFrame({"beta": beta, "t": beta/se}, index=["const", "age", "dd60"])
    # daily excess by age bucket per window
    r["ageb"] = pd.cut(r["age"], [0, 20, 40, 100])
    out["ex1 by window x age"] = r.pivot_table(index="win", columns="ageb", values="ex1",
        aggfunc=lambda x: round(x.mean()*1e4, 1), observed=True)
    out["n by window x age"] = r.pivot_table(index="win", columns="ageb", values="ex1", aggfunc="size", observed=True)
    return out
