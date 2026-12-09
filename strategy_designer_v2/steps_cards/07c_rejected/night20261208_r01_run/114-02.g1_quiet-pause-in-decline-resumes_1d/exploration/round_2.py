def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    drift = {}
    for H in (5, 10, 20):
        for coin, wins in bars.items():
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(allr) if allr else np.nan
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            tr = df["regime_trend"].values
            ag = df["regime_agitation"].values
            age = np.zeros(len(df)); censored = np.zeros(len(df), bool); run = 0; cens = False
            for i in range(len(df)):
                if tr[i] == "falling":
                    if run == 0:
                        cens = (i == 0)
                    run += 1
                else:
                    run = 0; cens = False
                age[i] = run; censored[i] = cens
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            absr = pd.Series(np.abs(r1)).shift(1).rolling(30).mean().values
            rng5 = pd.Series(c).shift(1).rolling(5).apply(lambda x: x.max() - x.min(), raw=True).values / np.r_[np.nan, c[:-1]]
            W = rng5 / absr
            r5p = np.r_[[np.nan] * 5, c[5:] / c[:-5] - 1]
            r20p = np.r_[[np.nan] * 20, c[20:] / c[:-20] - 1]
            ts = pd.to_datetime(df["timestamp"])
            for i in range(0, len(df), 10):
                if tr[i] != "falling":
                    continue
                rec = dict(coin=coin, w=w, day=ts.iloc[i].normalize(), ag=ag[i], age=age[i] + 20,
                           cens=censored[i], W=W[i], r5=r5p[i], r20=r20p[i],
                           r5z=r5p[i] / (absr[i] * np.sqrt(5)) if absr[i] > 0 else np.nan)
                for H in (5, 10, 20):
                    if i + H < len(c):
                        rec[f"x{H}"] = c[i + H] / c[i] - 1 - drift[(coin, H)]
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    def summ(g, col):
        s = g[["day", col]].dropna()
        if len(s) < 3:
            return pd.Series({"n": len(s), "days": 0, "mean": np.nan, "t_day": np.nan})
        dd = (s[col] - s[col].mean()).groupby(s["day"]).sum()
        se = np.sqrt((dd ** 2).sum()) / len(s)
        return pd.Series({"n": len(s), "days": s["day"].nunique(), "mean": s[col].mean(), "t_day": s[col].mean() / se})
    un = d[~d["cens"]]
    un = un.assign(agebin=pd.cut(un["age"], [0, 40, 60, 90, 150, 400]))
    for H in (5, 10, 20):
        out[f"uncensored age (days since falling began) x{H}"] = un.groupby("agebin").apply(lambda g: summ(g, f"x{H}"))
    out["censored (falling at window start) x20"] = summ(d[d["cens"]], "x20")
    s = un[["age", "x20"]].dropna()
    r = stats.spearmanr(s["age"], s["x20"])
    out["spearman age vs x20 uncensored"] = f"rho {r.correlation:.3f} p {r.pvalue:.3f} n {len(s)}"
    d["r20q"] = pd.qcut(d["r20"], 5, labels=False, duplicates="drop")
    out["past 20d return quintile (0=deepest fall) x10"] = d.groupby("r20q").apply(lambda g: summ(g, "x10"))
    out["past 20d return quintile x20"] = d.groupby("r20q").apply(lambda g: summ(g, "x20"))
    d["Wq"] = pd.qcut(d["W"], 3, labels=["quiet", "mid", "wide"])
    d["dir"] = np.where(d["r5"] < 0, "down5", "up5")
    out["range tercile x 5d direction x10"] = d.groupby(["Wq", "dir"]).apply(lambda g: summ(g, "x10"))
    young = un[un["age"] <= 60]
    out["young (<=60d) by agitation x20"] = young.groupby("ag").apply(lambda g: summ(g, "x20"))
    young = young.assign(r20q=pd.qcut(young["r20"], 3, labels=["deep", "mid", "shallow"]))
    out["young by past 20d return tercile x20"] = young.groupby("r20q").apply(lambda g: summ(g, "x20"))
    out["young by coin x20"] = young.groupby("coin").apply(lambda g: summ(g, "x20"))
    out["young by year x20"] = young.groupby(young["day"].dt.year).apply(lambda g: summ(g, "x20"))
    return out
