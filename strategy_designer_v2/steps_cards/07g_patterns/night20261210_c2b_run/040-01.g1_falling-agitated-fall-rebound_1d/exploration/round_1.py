def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]; v = b["volume"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "pos_in_win": np.arange(len(b)),
                "r1": r1, "z1": r1 / sd20,
                "r3": c / c.shift(3) - 1, "r5": c / c.shift(5) - 1,
                "r10": c / c.shift(10) - 1, "r20": c / c.shift(20) - 1,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "rng": (h - l) / c / sd20,
                "dd20": c / h.rolling(20).max() - 1,
                "dl20": c / l.rolling(20).min() - 1,
                "vol_ratio": v / v.rolling(20).mean(),
                "sd_ratio": r1.rolling(5).std() / r1.rolling(60).std(),
                "gap_body": (c - o) / o / sd20,
                "dn_streak": (r1 < 0).astype(int).groupby((r1 >= 0).cumsum()).cumsum(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "n1": c.shift(-1) / c - 1,
                "n3": c.shift(-3) / c - 1,
                "n5": c.shift(-5) / c - 1,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "pos": b["postRebalance_current_allocation"],
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mean_all = {k: d.groupby("coin")[k].mean() for k in ["n1", "n3", "n5"]}
    for k in ["n1", "n3", "n5"]:
        d[k + "x"] = d[k] - d["coin"].map(mean_all[k])
    fa = d[d.fa].copy()
    out = {}
    out["fa counts"] = pd.Series({"fa bars": len(fa), "all bars": len(d), "fa mean n1x": fa.n1x.mean(),
                                  "fa t n1x": stats.ttest_1samp(fa.n1x.dropna(), 0).statistic})
    feats = ["z1", "r3", "r5", "r10", "r20", "clv", "rng", "dd20", "dl20", "vol_ratio", "sd_ratio", "gap_body", "dn_streak"]
    res = []
    for f in feats:
        for k, step in [("n1x", 1), ("n3x", 3), ("n5x", 5)]:
            s = fa[fa.pos_in_win % step == 0][[f, k]].dropna()
            if len(s) < 30: continue
            rho, p = stats.spearmanr(s[f], s[k])
            q = pd.qcut(s[f].rank(method="first"), 5, labels=False)
            m = s.groupby(q)[k].mean()
            res.append({"feat": f, "h": k, "n": len(s), "rho": round(rho, 3), "p": round(p, 4),
                        "q1": m.iloc[0], "q3": m.iloc[2], "q5": m.iloc[4],
                        "t_q5_q1": stats.ttest_ind(s[k][q == 4], s[k][q == 0], equal_var=False).statistic})
    out["features in FA"] = pd.DataFrame(res)
    out["weekday FA n1x"] = fa.groupby("wd")["n1x"].agg(["mean", "count", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    out["by window FA n1x"] = fa.groupby("win")["n1x"].agg(["mean", "count"])
    # held vs not held
    out["held vs flat"] = fa.groupby(fa.pos > 0)["n1x"].agg(["mean", "count"])
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["win"] = w; dd.append(x)
    dd = pd.concat(dd)
    br = dd.groupby(["win", "day"])["book_return"].mean().dropna()
    out["book day dist"] = br.describe()
    out["book top10 share of sum"] = br.nlargest(10).sum() / br.sum()
    return out
