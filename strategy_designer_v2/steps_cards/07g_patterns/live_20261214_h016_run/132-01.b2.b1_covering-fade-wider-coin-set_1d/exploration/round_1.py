def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allf = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            fwd = c.shift(-H) / c - 1
            idx = np.arange(0, len(b), H)
            allf.append(fwd.iloc[idx].dropna())
        drift[coin] = pd.concat(allf).mean() if allf else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); o = b["open"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float); v = b["volume"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            f = pd.DataFrame({
                "z1": r1 / sd20,
                "z3": (c / c.shift(3) - 1) / (sd20 * np.sqrt(3)),
                "z10": (c / c.shift(10) - 1) / (sd20 * np.sqrt(10)),
                "z20": (c / c.shift(20) - 1) / (sd20 * np.sqrt(20)),
                "volr": v / v.rolling(20).mean(),
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "upwick": (h - np.maximum(c, o)) / (h - l).replace(0, np.nan),
                "range_sd": ((h - l) / c) / sd20,
                "pos20": (c - l.rolling(20).min()) / (h.rolling(20).max() - l.rolling(20).min()),
                "dist_hi20": (c / h.rolling(20).max() - 1) / sd20,
                "volchg": sd20 / r1.rolling(60).std(),
            })
            f["fwd"] = c.shift(-H) / c - 1
            f["coin"] = coin; f["win"] = w
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["year"] = pd.to_datetime(b["timestamp"]).dt.year
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            f = f.iloc[np.arange(0, len(b), H)]
            rows.append(f)
    d = pd.concat(rows)
    d = d[d["ca"] & d["fwd"].notna()].copy()
    d["s"] = -(d["fwd"] - d["coin"].map(drift))
    d["tot"] = -d["fwd"]
    out = {}
    out["n cases, days, mean short excess, mean short total"] = pd.Series(
        {"n": len(d), "days": d["day"].nunique(), "s": d["s"].mean(),
         "t": d["s"].mean() / d["s"].std() * np.sqrt(len(d)), "tot": d["tot"].mean()})
    feats = ["z1", "z3", "z10", "z20", "volr", "clv", "upwick", "range_sd", "pos20", "dist_hi20", "volchg"]
    res = {}
    for ft in feats:
        x = d[[ft, "s"]].dropna()
        x = x[np.isfinite(x[ft])]
        rho, p = stats.spearmanr(x[ft], x["s"])
        q = pd.qcut(x[ft], 5, labels=False, duplicates="drop")
        g = x.groupby(q)["s"]
        top = x[q == q.max()]["s"]; bot = x[q == q.min()]["s"]
        tt = stats.ttest_ind(top, bot, equal_var=False)
        res[ft] = {"n": len(x), "rho": rho, "p": p, "q1": g.mean().iloc[0], "q2": g.mean().iloc[1],
                   "q3": g.mean().iloc[2], "q4": g.mean().iloc[3], "q5": g.mean().iloc[-1],
                   "q5-q1": top.mean() - bot.mean(), "t": tt.statistic}
    out["feature quintiles of short excess 5d"] = pd.DataFrame(res).T.round(4)
    out["by weekday"] = d.groupby("wd")["s"].agg(["count", "mean", "std"]).round(4)
    out["by year"] = d.groupby("year")["s"].agg(["count", "mean"]).round(4)
    out["by coin"] = d.groupby("coin")["s"].agg(["count", "mean"]).round(4)
    # interaction: z1>0 rallies graded by volume
    up = d[d["z1"] > 1]
    out["z1>1: n, mean, rho volr"] = pd.Series({"n": len(up), "mean": up["s"].mean(),
        "rho_volr": stats.spearmanr(up["volr"], up["s"], nan_policy="omit")[0],
        "rho_upwick": stats.spearmanr(up["upwick"], up["s"], nan_policy="omit")[0]})
    return out
