def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    coinmean = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for i in range(0, n - H, H):
                allr.append(c[i + H] / c[i] - 1)
        coinmean[coin] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = (h - l)
            mr20 = rng.rolling(20).mean()
            b["r1"] = c.pct_change()
            b["r3"] = c / c.shift(3) - 1
            b["r10"] = c / c.shift(10) - 1
            b["r20"] = c / c.shift(20) - 1
            h3 = h.rolling(3).max(); l3 = l.rolling(3).min()
            b["st3"] = (h3 - l3) / mr20
            b["st1"] = rng / mr20
            b["loc3"] = (c - l3) / (h3 - l3)
            b["loc1"] = (c - l) / rng
            b["dhi20"] = c / h.rolling(20).max() - 1
            b["vr"] = b["volume"] / b["volume"].rolling(20).mean()
            b["vol20"] = b["r1"].rolling(20).std()
            b["z1"] = b["r1"] / b["vol20"]
            b["z3"] = b["r3"] / (b["vol20"] * np.sqrt(3))
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["fwd"] = c.shift(-H) / c - 1
            b["exc"] = b["fwd"] - coinmean[coin]
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            g = b[(b["pos"] % H == 0) & b["fwd"].notna()]
            rows.append(g)
    d = pd.concat(rows)
    ra = d[d["ra"]].copy()
    out = {"n_grid_all": len(d), "n_grid_ra": len(ra),
           "ra_mean_exc": ra["exc"].mean(), "ra_t": stats.ttest_1samp(ra["exc"], 0).statistic}
    res = []
    for f in ["r1", "r3", "r10", "r20", "st3", "st1", "loc3", "loc1", "dhi20", "vr", "vol20", "z1", "z3"]:
        x = ra[[f, "exc"]].dropna()
        x = x[np.isfinite(x[f])]
        if len(x) < 30: continue
        q = pd.qcut(x[f], 5, labels=False, duplicates="drop")
        top = x["exc"][q == q.max()]; bot = x["exc"][q == 0]
        rho, p = stats.spearmanr(x[f], x["exc"])
        res.append({"feat": f, "n": len(x), "spearman": rho, "p": p,
                    "q1": bot.mean(), "q5": top.mean(),
                    "q5-q1": top.mean() - bot.mean(),
                    "t_welch": stats.ttest_ind(top, bot, equal_var=False).statistic})
    out["features_ra"] = pd.DataFrame(res).set_index("feat").round(4)
    # quintile profiles for a few
    for f in ["r3", "z3", "dhi20", "loc3", "st3"]:
        x = ra[[f, "exc"]].dropna(); x = x[np.isfinite(x[f])]
        q = pd.qcut(x[f], 5, labels=False, duplicates="drop")
        out["q_" + f] = x.groupby(q)["exc"].agg(["count", "mean", "median"]).round(4)
    out["wd_ra"] = ra.groupby("wd")["exc"].agg(["count", "mean"]).round(4)
    # in RA, up3 vs down3
    up = ra[ra["r3"] > 0]["exc"]; dn = ra[ra["r3"] <= 0]["exc"]
    out["up3_vs_dn3"] = pd.Series({"n_up": len(up), "m_up": up.mean(), "n_dn": len(dn), "m_dn": dn.mean(),
                                   "t": stats.ttest_ind(up, dn, equal_var=False).statistic})
    # by coin in RA
    out["coin_ra"] = ra.groupby("coin")["exc"].agg(["count", "mean"]).round(4)
    return out
