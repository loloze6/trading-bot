def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=20).std()
            b["sd"] = sd
            b["r1"] = r1
            b["r3"] = c / c.shift(3) - 1
            b["r5"] = c / c.shift(5) - 1
            b["rng"] = (b["high"] - b["low"]) / c.shift(1)
            b["first_up"] = (r1 > 0) & (r1.shift(1) < 0)
            for h in (1, 2, 3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    drift = {h: df.groupby("coin")[f"f{h}"].apply(lambda s: s.iloc[::1].mean()) for h in (1, 2, 3, 5, 10)}
    out = {}
    fa = df[df["fa"]].copy()
    out["fa bars per coin"] = fa.groupby("coin").size()
    res = []
    for h in (1, 2, 3, 5, 10):
        g = fa[fa["pos"] % h == 0].copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        g["z3"] = g["r3"] / (g["sd"] * np.sqrt(3))
        g["z1"] = g["r1"] / g["sd"]
        g = g.dropna(subset=["ex", "z3", "z1"])
        for name, sub in [("all", g), ("first_up", g[g["first_up"]]),
                          ("r3>0", g[g["r3"] > 0]), ("r3 top tercile", g[g["z3"] > g["z3"].quantile(2/3)]),
                          ("r3 bottom tercile", g[g["z3"] < g["z3"].quantile(1/3)])]:
            x = sub["ex"]
            res.append({"h": h, "set": name, "n": len(x), "mean_ex_%": 100 * x.mean(),
                        "t": stats.ttest_1samp(x, 0).statistic if len(x) > 2 else np.nan,
                        "corr_z3": sub[["ex", "z3"]].corr().iloc[0, 1],
                        "corr_z1": sub[["ex", "z1"]].corr().iloc[0, 1]})
    out["fwd excess (long sign) by set, horizon"] = pd.DataFrame(res)
    # tercile by z3 per year for h=3
    g = fa[fa["pos"] % 3 == 0].copy()
    g["ex"] = g["f3"] - g["coin"].map(drift[3]); g["z3"] = g["r3"] / (g["sd"] * np.sqrt(3))
    g = g.dropna(subset=["ex", "z3"])
    g["q"] = pd.qcut(g["z3"], 3, labels=["low", "mid", "high"])
    out["h3 ex% by z3 tercile x coin"] = (g.pivot_table(index="coin", columns="q", values="ex", aggfunc="mean") * 100)
    out["h3 ex% by z3 tercile x year"] = (g.pivot_table(index="year", columns="q", values="ex", aggfunc="mean") * 100)
    out["h3 n by year"] = g.groupby("year").size()
    # first-up day: forecast quartile vs next-day
    fu = fa[fa["first_up"]].dropna(subset=["f1"]).copy()
    fu["ex1"] = fu["f1"] - fu["coin"].map(drift[1])
    fu["rngz"] = fu["rng"] / fu["sd"]; fu["z1"] = fu["r1"] / fu["sd"]
    fu["qr"] = pd.qcut(fu["rngz"], 4, labels=False); fu["qz"] = pd.qcut(fu["z1"], 4, labels=False)
    out["first-up next-day ex% by range quartile"] = fu.groupby("qr")["ex1"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"]*100)
    out["first-up next-day ex% by rise quartile"] = fu.groupby("qz")["ex1"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"]*100)
    out["first-up f3 ex% by rise quartile"] = fu.groupby("qz")["f3"].mean() * 100
    return out
