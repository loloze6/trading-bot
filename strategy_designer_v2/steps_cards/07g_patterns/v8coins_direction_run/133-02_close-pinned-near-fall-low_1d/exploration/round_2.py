def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            ret3 = (c / c.shift(3) - 1) / (sd20 * np.sqrt(3))
            ret5 = (c / c.shift(5) - 1) / (sd20 * np.sqrt(5))
            ret10 = (c / c.shift(10) - 1) / (sd20 * np.sqrt(10))
            low6 = b["low"].astype(float).rolling(6).min()
            high6 = b["high"].astype(float).rolling(6).max()
            pos6 = (c - low6) / (high6 - low6)
            f5 = c.shift(-5) / c - 1
            rows.append(pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                "ret3": ret3, "ret5": ret5, "ret10": ret10, "pos6": pos6, "f5": f5}))
    A = pd.concat(rows, ignore_index=True)
    out = {}
    def build(off):
        g = A[(A["pos"] % 5) == off].dropna(subset=["f5"]).copy()
        g0 = A[(A["pos"] % 5) == 0].dropna(subset=["f5"])
        drift = g0.groupby("coin")["f5"].mean(); usual = g0.groupby("coin")["f5"].std()
        g["u"] = (g["f5"] - g["coin"].map(drift)) / g["coin"].map(usual)
        g["reg"] = g["trend"] + " " + g["agit"]
        return g[g["trend"] != "unknown"]
    def tday(x, d):
        s = pd.Series(x.values - x.mean()).groupby(d.values).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / len(x)
        return x.mean() / se, G
    # signed-signal tests: sign(feature centred) * u, graded slope
    res = {}
    for off in range(5):
        g = build(off)
        for col in ["ret3", "ret5", "ret10", "pos6"]:
            gg = g.dropna(subset=[col])
            z = gg[col] - (0.5 if col == "pos6" else 0)
            rho = stats.spearmanr(gg[col], gg["u"])[0]
            res[(off, col)] = round(rho, 3)
    out["ALL regimes spearman feature vs next-5d unusual, by grid offset"] = pd.Series(res).unstack()
    g = build(0)
    # momentum continuation per window: sign of ret5 * u
    for col in ["ret5", "pos6"]:
        gg = g.dropna(subset=[col]).copy()
        gg["s"] = np.sign(gg[col] - (0.5 if col == "pos6" else 0)) * gg["u"]
        t, G = tday(gg["s"], gg["day"])
        out[f"{col}: signed continuation mean, day-t, days"] = pd.Series({"n": len(gg), "mean": gg["s"].mean(), "t": t, "days": G})
        out[f"{col}: signed by regime"] = gg.groupby("reg")["s"].agg(["count", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
        out[f"{col}: signed by year"] = gg.groupby(gg["day"].dt.year)["s"].agg(["count", "mean"])
        out[f"{col}: signed by coin"] = gg.groupby("coin")["s"].agg(["count", "mean"])
    # choppy agitated reversal on pos6
    ca = g[g["reg"] == "choppy agitated"].dropna(subset=["pos6"]).copy()
    ca["q"] = pd.qcut(ca["pos6"].rank(method="first"), 3, labels=False)
    out["choppy agitated pos6 terciles"] = ca.groupby("q")["u"].agg(["count", "mean"])
    return out
