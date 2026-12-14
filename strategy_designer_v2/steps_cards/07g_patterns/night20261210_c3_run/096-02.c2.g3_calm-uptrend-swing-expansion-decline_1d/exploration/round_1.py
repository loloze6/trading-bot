def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [5, 10, 15]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c, h, l, o = b["close"], b["high"], b["low"], b["open"]
            f = pd.DataFrame({"coin": coin, "win": w})
            f["pos"] = np.arange(len(b))
            f["rc"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            f["fc"] = b["forecast"].values
            rng = (h - l) / c
            f["r1"] = c.pct_change()
            f["wide"] = rng / rng.rolling(20, min_periods=15).mean().shift(1)
            f["cloc"] = ((c - l) / (h - l)).replace([np.inf, -np.inf], np.nan)
            f["r5"] = c / c.shift(5) - 1
            f["r10"] = c / c.shift(10) - 1
            f["r20"] = c / c.shift(20) - 1
            f["dhigh"] = c / h.rolling(20, min_periods=15).max() - 1
            f["vol20"] = c.pct_change().rolling(20, min_periods=15).std()
            f["volratio"] = c.pct_change().rolling(5).std() / f["vol20"]
            f["upwick"] = ((h - np.maximum(o, c)) / (h - l)).replace([np.inf, -np.inf], np.nan)
            f["downshock"] = (-f["r1"]).clip(lower=0) / f["vol20"].shift(1) * (1 - f["cloc"])
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            for k in H:
                f[f"fw{k}"] = c.shift(-k) / c - 1
                f[f"g{k}"] = (f["pos"] % k == 0)
            f["fw1"] = c.shift(-1) / c - 1
            rows.append(f)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    # coin means on grid over all windows
    for k in H + [1]:
        g = D[f"g{k}"] if k > 1 else pd.Series(True, index=D.index)
        m = D[g].groupby("coin")[f"fw{k}"].mean()
        D[f"ex{k}"] = D[f"fw{k}"] - D["coin"].map(m)
    out["rc share bars"] = float(D["rc"].mean())
    feats = ["r1", "wide", "cloc", "r5", "r10", "r20", "dhigh", "vol20", "volratio", "upwick", "downshock", "fc"]
    res = []
    for k in H:
        S = D[D["rc"] & D[f"g{k}"]]
        for ft in feats:
            s = S[[ft, f"ex{k}"]].dropna()
            if len(s) < 30: continue
            lr = stats.linregress(s[ft], s[f"ex{k}"])
            res.append({"h": k, "feat": ft, "n": len(s), "slope_t": lr.slope / lr.stderr, "corr": lr.rvalue})
    out["rc grid regressions"] = pd.DataFrame(res).round(3)
    # quintiles of key features, h=10
    q = []
    S = D[D["rc"] & D["g10"]]
    for ft in ["r5", "r10", "r20", "dhigh", "wide", "downshock", "volratio"]:
        s = S[[ft, "ex10"]].dropna()
        s["q"] = pd.qcut(s[ft].rank(method="first"), 5, labels=False)
        for qq, gg in s.groupby("q"):
            q.append({"feat": ft, "q": qq, "n": len(gg), "mean_ex10": gg["ex10"].mean(), "t": gg["ex10"].mean() / (gg["ex10"].std() / np.sqrt(len(gg)))})
    out["rc quintiles h10"] = pd.DataFrame(q).round(4)
    R = D[D["rc"]]
    out["rc weekday next day"] = R.groupby("wd")["ex1"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))]).round(4)
    out["rc by window ex10 grid"] = S.groupby("win")["ex10"].agg(["count", "mean"]).round(4)
    return out
