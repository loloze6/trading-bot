def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            # age of current trend state within window (censored at window start)
            age = np.zeros(n); cens = np.zeros(n, bool)
            for i in range(n):
                if i > 0 and tr[i] == tr[i-1]:
                    age[i] = age[i-1] + 1; cens[i] = cens[i-1]
                else:
                    age[i] = 0; cens[i] = (i == 0)
            r5 = pd.Series(c).pct_change(5).values
            r20 = pd.Series(c).pct_change(20).values
            lr = np.log(pd.Series(c)).diff()
            vol20 = lr.rolling(20).std().values
            hi20 = pd.Series(b["high"].values).rolling(20).max().values
            lo20 = pd.Series(b["low"].values).rolling(20).min().values
            pos20 = (c - lo20) / (hi20 - lo20)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n - H, H):
                rows.append(dict(coin=coin, w=w, i=i, fwd=c[i+H]/c[i]-1, trend=tr[i], agit=ag[i],
                                 age=age[i], cens=cens[i], r5=r5[i], r20=r20[i], vol=vol20[i],
                                 pos=pos20[i], wd=ts[i].dayofweek, alloc=b["postRebalance_current_allocation"].values[i],
                                 fc=b["forecast"].values[i], year=ts[i].year, day=ts[i].normalize()))
    d = pd.DataFrame(rows)
    mu = d.groupby("coin")["fwd"].transform("mean")
    d["ex"] = d["fwd"] - mu
    out = {}
    def summ(g):
        return pd.Series({"n": len(g), "mean_fwd%": 100*g["fwd"].mean(), "mean_ex%": 100*g["ex"].mean(),
                          "t_ex": stats.ttest_1samp(g["ex"].dropna(), 0)[0] if len(g) > 2 else np.nan,
                          "up%": 100*(g["fwd"] > 0).mean()})
    out["by_trend_agit"] = d.groupby(["trend", "agit"]).apply(summ)
    f = d[(d.trend == "falling")].copy()
    f["agebin"] = pd.cut(f["age"], [-1, 20, 40, 80, 160, 2000])
    out["falling_by_age"] = f.groupby("agebin").apply(summ)
    out["falling_by_age_uncens"] = f[~f.cens].groupby("agebin").apply(summ)
    f["r5q"] = pd.qcut(f["r5"], 5, duplicates="drop")
    out["falling_by_r5"] = f.groupby("r5q").apply(summ)
    f["r20q"] = pd.qcut(f["r20"], 5, duplicates="drop")
    out["falling_by_r20"] = f.groupby("r20q").apply(summ)
    f["posq"] = pd.qcut(f["pos"], 5, duplicates="drop")
    out["falling_by_pos20"] = f.groupby("posq").apply(summ)
    f["volq"] = pd.qcut(f["vol"], 4, duplicates="drop")
    out["falling_by_vol"] = f.groupby("volq").apply(summ)
    out["falling_by_agit"] = f.groupby("agit").apply(summ)
    out["falling_by_coin"] = f.groupby("coin").apply(summ)
    out["falling_by_year"] = f.groupby("year").apply(summ)
    # all regimes: r20 quintile
    a = d.dropna(subset=["r20"]).copy()
    a["r20q"] = a.groupby("trend")["r20"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    out["r20q_by_trend"] = a.groupby(["trend", "r20q"])["ex"].agg(["count", lambda x: 100*x.mean(),
                                                                    lambda x: stats.ttest_1samp(x, 0)[0]])
    # correlations in falling
    out["falling_spearman"] = pd.Series({k: stats.spearmanr(f[k], f["ex"], nan_policy="omit")[0]
                                         for k in ["age", "r5", "r20", "pos", "vol"]})
    # choppy regime age
    ch = d[d.trend == "choppy"].copy()
    ch["r20q"] = pd.qcut(ch["r20"], 5, duplicates="drop")
    out["choppy_by_r20"] = ch.groupby("r20q").apply(summ)
    out["choppy_by_agit"] = ch.groupby("agit").apply(summ)
    return out
