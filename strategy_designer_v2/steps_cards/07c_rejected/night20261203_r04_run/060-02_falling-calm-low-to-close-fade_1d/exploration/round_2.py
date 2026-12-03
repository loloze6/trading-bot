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
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "push": ((c - l) / c) / sd, "rng": ((h - l) / c) / sd,
                               "clv": (c - l) / (h - l).replace(0, np.nan),
                               "ret1": r / sd, "body": ((c - o) / c) / sd,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "fc": b["forecast"].astype(float),
                               "alloc": b["postRebalance_current_allocation"].astype(float)})
            for H in [1, 2, 3, 5]:
                df[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for H in [1, 2, 3, 5]:
        g = d[d["pos"] % H == 0]
        d[f"x{H}"] = d[f"f{H}"] - d["coin"].map(g.groupby("coin")[f"f{H}"].mean())
    fc = d[(d.trend == "falling") & (d.agit == "calm")].copy()
    out = {}
    def clus(g, H):
        g = g[g["pos"] % H == 0].dropna(subset=[f"x{H}"])
        x = g[f"x{H}"]; m = x.mean()
        dev = (x - m).groupby(g["day"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / len(x) if G > 1 else np.nan
        return pd.Series({"n": len(x), "days": G, "mean_x_%": 100 * m, "t_clustered": m / se if se else np.nan})
    case = fc[fc.push >= 1.0]; non = fc[fc.push < 1.0]
    out["forecast<0 bars vs my cases"] = pd.Series({"fc<0 in regime": int((fc.fc < 0).sum()), "push>=1": len(case),
                                                    "both": int(((fc.fc < 0) & (fc.push >= 1)).sum())})
    out["clustered, cases vs non-cases vs all regime"] = pd.DataFrame(
        {f"{k} H{H}": clus(g, H) for H in [1, 3, 5] for k, g in [("case", case), ("non", non), ("all", fc)]}).T
    a = case.dropna(subset=["x1"])["x1"]; b2 = non.dropna(subset=["x1"])["x1"]
    out["Welch case minus non H1"] = pd.Series({"diff_%": 100 * (a.mean() - b2.mean()), "t": stats.ttest_ind(a, b2, equal_var=False).statistic})
    exl = fc[fc.coin != "LTCUSD"]
    out["without LTC: case/non/all H1"] = pd.DataFrame({k: clus(g, 1) for k, g in
        [("case", exl[exl.push >= 1]), ("non", exl[exl.push < 1]), ("all", exl)]}).T
    out["all regime by coin H1 clustered"] = fc.groupby("coin").apply(lambda g: clus(g, 1))
    # slope of x1 on push within cases, and on ret1 in regime
    cc = case.dropna(subset=["x1", "push"])
    sl = stats.linregress(cc["push"], cc["x1"])
    out["slope x1 on push (cases)"] = pd.Series({"slope_%": 100 * sl.slope, "t": sl.slope / sl.stderr, "n": len(cc)})
    # up day closing high vs up day closing low
    up = fc[fc.ret1 > 0]
    up = up.assign(hi=np.where(up.clv >= 0.5, "up close high", "up close low"))
    out["up days by close location H1"] = up.groupby("hi").apply(lambda g: clus(g, 1))
    out["up days by close location H3"] = up.groupby("hi").apply(lambda g: clus(g, 3))
    fc["bq"] = pd.qcut(fc["body"], 5, labels=False, duplicates="drop")
    out["body (close-open, vol units) quintile H1"] = fc.groupby("bq").apply(lambda g: clus(g, 1))
    out["body quintile H3"] = fc.groupby("bq").apply(lambda g: clus(g, 3))
    out["cases by year H1"] = case.groupby(case.day.dt.year).apply(lambda g: clus(g, 1))
    return out
