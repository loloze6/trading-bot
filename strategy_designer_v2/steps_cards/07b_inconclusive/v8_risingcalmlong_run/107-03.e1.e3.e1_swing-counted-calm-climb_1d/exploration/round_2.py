def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    fc = "debug_info.components.swing_rise.post_pipeline_value"
    horizons = [5, 10, 20]
    out = {}
    res = {}
    for H in horizons:
        means = {}
        for coin, ws in bars.items():
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                rs.extend(list(c[idx + H] / c[idx] - 1))
            means[coin] = np.mean(rs) if rs else np.nan
        rows = []
        for coin, ws in bars.items():
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                n = len(c)
                ret20 = pd.Series(c).pct_change(20).values
                for i in range(0, n, H):
                    if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "calm":
                        continue
                    f = b.loc[i, fc] if fc in b.columns else np.nan
                    if not (f > 0) or i + H >= n:
                        continue
                    rows.append(dict(coin=coin, window=w, f=f, ret20=ret20[i],
                                     day=str(b.loc[i, "timestamp"])[:10],
                                     year=pd.Timestamp(b.loc[i, "timestamp"]).year,
                                     x=c[i + H] / c[i] - 1 - means[coin], tot=c[i + H] / c[i] - 1))
        res[H] = pd.DataFrame(rows)

    def ols_t(d, cols):
        d = d.dropna(subset=cols + ["x"])
        y = d["x"].values; X = np.column_stack([np.ones(len(d))] + [d[c].values for c in cols]); cl = d["day"].values
        XtXi = np.linalg.inv(X.T @ X); beta = XtXi @ X.T @ y; e = y - X @ beta
        meat = np.zeros((X.shape[1],) * 2)
        for g in np.unique(cl):
            s = X[cl == g].T @ e[cl == g]; meat += np.outer(s, s)
        G = len(np.unique(cl)); V = XtXi @ meat @ XtXi * G / (G - 1)
        return beta[1], beta[1] / np.sqrt(V[1, 1]), len(d), G

    summ = []
    for H, d in res.items():
        for name, sub in [("all", d), ("BTC only", d[d.coin == "BTCUSD"]), ("ETH only", d[d.coin == "ETHUSD"]),
                          ("not BTC/ETH", d[~d.coin.isin(["BTCUSD", "ETHUSD"])]),
                          ("year<=2018", d[d.year <= 2018]), ("year>=2019", d[d.year >= 2019]),
                          ("no 2017", d[d.year != 2017])]:
            try:
                b, t, n, G = ols_t(sub, ["f", "ret20"])
            except Exception:
                b, t, n, G = np.nan, np.nan, len(sub), np.nan
            summ.append(dict(H=H, subset=name, n=n, days=G, coef=b, t=t))
    out["forecast t with ret20 control, by subset and horizon"] = pd.DataFrame(summ)
    d = res[10].copy()
    d["fq"] = pd.qcut(d["f"], 3, labels=["low", "mid", "high"])
    g = d.groupby("fq")
    out["10d grid: by forecast tercile"] = pd.DataFrame({"n": g.size(), "x_mean": g["x"].mean(),
        "tot_mean": g["tot"].mean(), "share_up": g["tot"].apply(lambda s: (s > 0).mean()),
        "t_x": g["x"].apply(lambda s: stats.ttest_1samp(s, 0).statistic)})
    g = d.groupby("year")
    out["10d grid: by year"] = pd.DataFrame({"n": g.size(), "x": g["x"].mean(),
        "corr_f_x": g.apply(lambda s: s["f"].corr(s["x"]))})
    return out
