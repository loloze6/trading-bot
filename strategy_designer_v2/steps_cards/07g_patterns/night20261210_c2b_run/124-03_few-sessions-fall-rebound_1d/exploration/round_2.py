def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    feats = ["ret10", "ret3", "r1", "vol20", "rng", "clpos", "top2", "volr", "fc", "ddhi"]
    res = []
    for H in [1, 2, 3, 10]:
        rows, allg = [], []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float); n = len(b)
                r1 = c.pct_change(); lr = np.log(c).diff()
                def t2(x):
                    net = x.sum()
                    if net >= 0: return 0.0
                    return np.sort(x[x < 0])[:2].sum() / net
                F = pd.DataFrame({
                    "ret10": c / c.shift(10) - 1, "ret3": c / c.shift(3) - 1, "r1": r1,
                    "vol20": r1.rolling(20).std(), "rng": (b["high"] - b["low"]) / c,
                    "clpos": (c - b["low"]) / (b["high"] - b["low"]),
                    "top2": lr.rolling(10).apply(t2, raw=True),
                    "volr": b["volume"] / b["volume"].rolling(20).mean(),
                    "fc": b["forecast"].astype(float),
                    "ddhi": c / b["high"].astype(float).rolling(60).max() - 1})
                fwd = c.shift(-H) / c - 1
                inr = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
                for i in range(0, n - H, H):
                    allg.append((coin, fwd.iloc[i]))
                    if inr.iloc[i]:
                        d = F.iloc[i].to_dict(); d.update(coin=coin, fwd=fwd.iloc[i], hr=i)
                        rows.append(d)
        g = pd.DataFrame(rows)
        dr = pd.DataFrame(allg, columns=["coin", "f"]).groupby("coin")["f"].mean()
        g["ex"] = g["fwd"] - g["coin"].map(dr)
        g = g.dropna(subset=["ex"])
        res.append({"feat": "_all", "H": H, "n": len(g), "lo": np.nan, "hi": g["ex"].mean(),
                    "t": stats.ttest_1samp(g["ex"], 0).statistic})
        for f in feats:
            d = g.dropna(subset=[f])
            if len(d) < 30: continue
            q = pd.qcut(d[f].rank(method="first"), 3, labels=[0, 1, 2])
            sl = stats.linregress(d[f], d["ex"])
            res.append({"feat": f, "H": H, "n": len(d), "lo": d.loc[q == 0, "ex"].mean(),
                        "hi": d.loc[q == 2, "ex"].mean(), "t": sl.slope / sl.stderr})
    out["feat_by_H"] = pd.DataFrame(res).round(4)
    # book: largest days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, w=w))
    D = pd.concat(dd).dropna(subset=["book_return"])
    D = D[D["book_return"] != 0]
    out["book_nonzero_days"] = len(D)
    out["book_mean_t"] = pd.Series({"mean": D["book_return"].mean(),
                                    "t": stats.ttest_1samp(D["book_return"], 0).statistic})
    out["book_by_coin"] = D.groupby("coin")["book_return"].agg(["mean", "count"]).round(5)
    s = D.sort_values("book_return")
    out["worst10_share_of_sum"] = s["book_return"].head(10).sum() / D["book_return"].sum()
    out["best10_share_of_sum"] = s["book_return"].tail(10).sum() / D["book_return"].sum()
    # trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            T.append(t.assign(coin=coin))
    T = pd.concat(T)
    T["dur_d"] = T["duration_minutes"] / 1440
    T["dq"] = pd.qcut(T["dur_d"].rank(method="first"), 3, labels=["short", "mid", "long"])
    out["trades_by_duration"] = T.groupby("dq")[["net_profit_loss_percent", "dur_d"]].agg(["mean", "count"]).round(3)
    out["trades_n_mean_t"] = pd.Series({"n": len(T), "mean": T["net_profit_loss_percent"].mean(),
                                        "t": stats.ttest_1samp(T["net_profit_loss_percent"], 0).statistic})
    return out
