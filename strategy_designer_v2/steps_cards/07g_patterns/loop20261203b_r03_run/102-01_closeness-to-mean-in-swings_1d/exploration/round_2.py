def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    allrows = []
    for coin, wins in data["bars"].items():
        frames = []
        fw = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            b["fwd5"] = c.shift(-5) / c - 1
            b["r1"] = c.pct_change()
            b["vol30"] = b["r1"].rolling(30).std()
            b["vratio"] = b["r1"].rolling(10).std() / b["vol30"]
            b["vratio5"] = b["r1"].rolling(5).std() / b["vol30"]
            b["r20z"] = (c / c.shift(20) - 1) / (b["vol30"] * np.sqrt(20))
            b["ma200"] = np.nan
            b["fc"] = b["forecast"].astype(float)
            b["win"] = w
            b["pos"] = np.arange(len(b))
            fw.append(b.loc[b["pos"] % 5 == 0, "fwd5"])
            frames.append(b)
        drift = pd.concat(fw).dropna().mean()
        for b in frames:
            b["ex"] = b["fwd5"] - drift
            b["coin"] = coin
            allrows.append(b)
    d = pd.concat(allrows)
    d = d[(d["regime_trend"] == "rising") & (d["regime_agitation"] == "agitated")]
    res = []
    for off in range(5):
        g = d[d["pos"] % 5 == off].dropna(subset=["ex"])
        for f in ["vratio", "vratio5", "r20z", "fc"]:
            x = g[[f, "ex"]].dropna()
            q = pd.qcut(x[f].rank(method="first"), 3, labels=[0, 1, 2])
            lo, hi = x["ex"][q == 0], x["ex"][q == 2]
            rho, p = stats.spearmanr(x[f], x["ex"])
            res.append({"off": off, "feat": f, "n": len(x), "lo": lo.mean(), "hi": hi.mean(),
                        "t": stats.ttest_ind(hi, lo, equal_var=False).statistic, "rho": rho})
    out["by grid offset"] = pd.DataFrame(res).round(4)
    g = d[d["pos"] % 5 == 0].dropna(subset=["ex", "vratio"])
    rr = []
    for key, col in [("coin", "coin"), ("win", "win")]:
        for k, x in g.groupby(col):
            if len(x) >= 8:
                rho, p = stats.spearmanr(x["vratio"], x["ex"])
                rr.append({"by": key, "k": k, "n": len(x), "rho": rho})
    out["vratio rho by coin/window"] = pd.DataFrame(rr).round(3)
    return out
