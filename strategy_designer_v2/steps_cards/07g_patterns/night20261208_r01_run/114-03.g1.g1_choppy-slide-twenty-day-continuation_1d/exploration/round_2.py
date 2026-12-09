def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            age = np.zeros(n)
            for i in range(n):
                age[i] = age[i-1] + 1 if i > 0 and tr[i] == tr[i-1] else 1
            prev = [None]*n
            last_other = None
            for i in range(n):
                if i > 0 and tr[i] != tr[i-1]:
                    last_other = tr[i-1]
                prev[i] = last_other
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n - H, H):
                fwd = c[i+H]/c[i]-1
                p20 = c[i]/c[i-20]-1 if i >= 20 else np.nan
                p10 = c[i]/c[i-10]-1 if i >= 10 else np.nan
                hi20 = c[max(0,i-20):i+1].max()
                dd20 = c[i]/hi20-1
                rows.append(dict(coin=coin, w=w, day=ts[i].normalize(), year=ts[i].year, fwd=fwd, p20=p20, p10=p10,
                                 dd20=dd20, trend=tr[i], agit=ag[i], age=age[i], prev=prev[i], wd=ts[i].dayofweek))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["usual"] = df.groupby("coin")["fwd"].transform("std")
    df["s"] = df["ex"]/df["usual"]
    def summ(g):
        d = g.groupby("day")["s"].sum()
        t = d.mean()/(d.std(ddof=1)/np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series(dict(n=len(g), days=len(d), mean_ex=g["ex"].mean(), strength=g["s"].mean(), t=t))
    def corr(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 5: return pd.Series(dict(n=len(g), rho=np.nan, p=np.nan))
        r, p = stats.spearmanr(g[x], g["ex"])
        return pd.Series(dict(n=len(g), rho=r, p=p))
    out = {}
    ch = df[df.trend == "choppy"].copy()
    out["choppy_corr_p20_by_prev"] = ch.groupby("prev").apply(lambda g: corr(g, "p20"))
    out["choppy_corr_p20_by_agit"] = ch.groupby("agit").apply(lambda g: corr(g, "p20"))
    out["choppy_corr_dd20"] = corr(ch, "dd20").to_frame().T
    out["all_corr_p20_by_trend"] = df.groupby("trend").apply(lambda g: corr(g, "p20"))
    cr = ch[ch.prev == "rising"]
    out["choppy_from_rising_by_year"] = cr.groupby("year").apply(summ)
    out["choppy_from_rising_by_coin"] = cr.groupby("coin").apply(summ)
    cr2 = cr.copy(); cr2["ageb"] = pd.cut(cr2["age"], [0, 10, 20, 40, 1000])
    out["choppy_from_rising_by_age"] = cr2.groupby("ageb").apply(summ)
    cr2["neg"] = np.sign(cr2["p20"])
    out["choppy_from_rising_by_p20sign"] = cr2.groupby("neg").apply(summ)
    cc = ch[(ch.agit == "calm") & (ch.p20 < 0)]
    out["choppy_calm_neg_by_year"] = cc.groupby("year").apply(summ)
    out["choppy_calm_neg_by_prev"] = cc.groupby("prev").apply(summ)
    # whole sample: top p20 quintile by year (momentum long check)
    df["p20q"] = pd.qcut(df["p20"], 5, labels=False)
    out["top_p20_by_trend"] = df[df.p20q == 4].groupby("trend").apply(summ)
    out["weekday_all"] = df.groupby("wd").apply(summ)
    # book: days, by weekday and largest days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, w=w))
    D = pd.concat(dd)
    D = D.dropna(subset=["book_return"])
    D = D[D.book_return != 0]
    out["book_active_coin_days"] = len(D)
    out["book_mean_by_weekday_bps"] = (D.groupby(pd.to_datetime(D["day"]).dt.dayofweek)["book_return"].agg(["count", "mean"]) * [1, 1e4])
    return out
