def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    allgrid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            n = len(b)
            r1 = c.pct_change()
            ret10 = c / c.shift(10) - 1
            ret3 = c / c.shift(3) - 1
            ret20 = c / c.shift(20) - 1
            vol20 = r1.rolling(20).std()
            hi20 = b["high"].astype(float).rolling(20).max()
            lo20 = b["low"].astype(float).rolling(20).min()
            pos20 = (c - lo20) / (hi20 - lo20)
            lr = np.log(c).diff()
            # top-2 share of net 10d fall
            def t2(x):
                net = x.sum()
                if net >= 0: return 0.0
                neg = np.sort(x[x < 0])[:2]
                return neg.sum() / net
            top2 = lr.rolling(10).apply(t2, raw=True)
            rng = (b["high"] - b["low"]) / c
            clpos = (c - b["low"]) / (b["high"] - b["low"])
            vol = b["volume"].astype(float)
            volr = vol / vol.rolling(20).mean()
            fwd = c.shift(-H) / c - 1
            for i in range(0, n - H, H):
                allgrid.append({"coin": coin, "fwd": fwd.iloc[i]})
                if b.loc[i, "regime_trend"] == "falling" and b.loc[i, "regime_agitation"] == "agitated":
                    rows.append({"coin": coin, "w": w, "fwd": fwd.iloc[i], "ret10": ret10.iloc[i], "ret3": ret3.iloc[i],
                                 "ret20": ret20.iloc[i], "r1": r1.iloc[i], "vol20": vol20.iloc[i], "pos20": pos20.iloc[i],
                                 "top2": top2.iloc[i], "rng": rng.iloc[i], "clpos": clpos.iloc[i], "volr": volr.iloc[i],
                                 "fc": b.loc[i, "forecast"], "wd": pd.Timestamp(b.loc[i, "timestamp"]).weekday(),
                                 "year": pd.Timestamp(b.loc[i, "timestamp"]).year})
    g = pd.DataFrame(rows)
    ag = pd.DataFrame(allgrid)
    drift = ag.groupby("coin")["fwd"].mean()
    g["ex"] = g["fwd"] - g["coin"].map(drift)
    g = g.dropna(subset=["ex"])
    out = {"n_regime_grid": len(g), "mean_ex": g["ex"].mean(), "t_ex": stats.ttest_1samp(g["ex"], 0).statistic}
    feats = ["ret10", "ret3", "ret20", "r1", "vol20", "pos20", "top2", "rng", "clpos", "volr", "fc"]
    res = []
    for f in feats:
        d = g.dropna(subset=[f])
        try:
            q = pd.qcut(d[f].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        except Exception:
            continue
        m = d.groupby(q)["ex"].agg(["mean", "count"])
        sl = stats.linregress(d[f], d["ex"])
        tt = stats.ttest_ind(d.loc[q == "hi", "ex"], d.loc[q == "lo", "ex"], equal_var=False).statistic
        res.append({"feat": f, "lo": m.loc["lo", "mean"], "mid": m.loc["mid", "mean"], "hi": m.loc["hi", "mean"],
                    "n": len(d), "slope_t": sl.slope / sl.stderr, "t_hi_lo": tt,
                    "spear": stats.spearmanr(d[f], d["ex"]).correlation})
    out["tertiles"] = pd.DataFrame(res).round(4)
    out["by_weekday"] = g.groupby("wd")["ex"].agg(["mean", "count"]).round(4)
    out["by_year"] = g.groupby("year")["ex"].agg(["mean", "count"]).round(4)
    out["by_coin"] = g.groupby("coin")["ex"].agg(["mean", "count"]).round(4)
    # book: days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, w=w))
    D = pd.concat(dd)
    out["book_by_window"] = D.groupby("w")["book_return"].agg(["mean", "count"]).round(5)
    return out
