def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            push = ((c - l) / c) / sd
            rng = ((h - l) / c) / sd
            clv = (c - l) / (h - l).replace(0, np.nan)
            ret1 = r / sd
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                               "push": push, "rng": rng, "clv": clv, "ret1": ret1, "sd": sd,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "fc": b["forecast"].astype(float)})
            for H in [1, 2, 3, 5]:
                df[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows, per horizon (non-overlapping)
    drift = {}
    for H in [1, 2, 3, 5]:
        g = d[d["pos"] % H == 0]
        drift[H] = g.groupby("coin")[f"f{H}"].mean()
        d[f"x{H}"] = d[f"f{H}"] - d["coin"].map(drift[H])
    fc = d[(d.trend == "falling") & (d.agit == "calm")].copy()
    out = {}
    out["regime bars per coin"] = fc.groupby("coin").size()
    def summ(g, H):
        g = g[g["pos"] % H == 0].dropna(subset=[f"x{H}"])
        x = g[f"x{H}"]
        t = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        return pd.Series({"n": len(x), "mean_x_%": 100 * x.mean(), "t": t})
    case = fc[fc.push >= 1.0]
    tab = {}
    for H in [1, 2, 3, 5]:
        tab[f"cases H{H}"] = summ(case, H)
        tab[f"allregime H{H}"] = summ(fc, H)
    out["cases vs all, by horizon (long-signed excess)"] = pd.DataFrame(tab).T
    # quintiles of push in regime, next day and 3 days
    fc["pq"] = pd.qcut(fc["push"], 5, labels=False, duplicates="drop")
    out["push quintile H1"] = fc.groupby("pq").apply(lambda g: summ(g, 1))
    out["push quintile H3"] = fc.groupby("pq").apply(lambda g: summ(g, 3))
    fc["rq"] = pd.qcut(fc["rng"], 5, labels=False, duplicates="drop")
    out["range quintile H1"] = fc.groupby("rq").apply(lambda g: summ(g, 1))
    fc["cq"] = pd.qcut(fc["clv"], 5, labels=False, duplicates="drop")
    out["close-location quintile H1"] = fc.groupby("cq").apply(lambda g: summ(g, 1))
    fc["dq"] = pd.qcut(fc["ret1"], 5, labels=False, duplicates="drop")
    out["day return (vol units) quintile H1"] = fc.groupby("dq").apply(lambda g: summ(g, 1))
    out["day return quintile H3"] = fc.groupby("dq").apply(lambda g: summ(g, 3))
    # wide AND high close
    wh = fc[(fc.rng >= fc.rng.quantile(0.6)) & (fc.clv >= 0.7)]
    out["wide & high close H1/H2/H3"] = pd.DataFrame({f"H{H}": summ(wh, H) for H in [1, 2, 3, 5]}).T
    out["cases by coin H1"] = case.groupby("coin").apply(lambda g: summ(g, 1))
    out["cases by window H1"] = case.groupby("w").apply(lambda g: summ(g, 1))
    return out
