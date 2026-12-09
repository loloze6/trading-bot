def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    daily = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            age = b.get("debug_info.components.fall_age.last_history_value")
            ret1 = pd.Series(c).pct_change().values
            ret5p = pd.Series(c).pct_change(5).values
            ret10p = pd.Series(c).pct_change(10).values
            ret20p = pd.Series(c).pct_change(20).values
            hi20 = pd.Series(b["high"].values).rolling(20).max().values
            lo20 = pd.Series(b["low"].values).rolling(20).min().values
            vol20 = pd.Series(ret1).rolling(20).std().values
            ts = pd.to_datetime(b["timestamp"])
            for t in range(0, n - H, H):
                rows.append(dict(coin=coin, w=w, trend=b["regime_trend"].iat[t], agit=b["regime_agitation"].iat[t],
                                 fwd=c[t+H]/c[t]-1, age=(abs(age.iat[t]) if age is not None and pd.notna(age.iat[t]) else np.nan),
                                 p5=ret5p[t], p10=ret10p[t], p20=ret20p[t],
                                 pos=(c[t]-lo20[t])/(hi20[t]-lo20[t]) if hi20[t] > lo20[t] else np.nan,
                                 vol=vol20[t], day=ts.iat[t].normalize()))
            for t in range(n-1):
                daily.append(dict(coin=coin, trend=b["regime_trend"].iat[t], agit=b["regime_agitation"].iat[t],
                                  r=c[t+1]/c[t]-1, wd=ts.iat[t].dayofweek, prev=ret1[t]))
    g = pd.DataFrame(rows)
    m = g.groupby("coin")["fwd"].mean()
    sd = g.groupby("coin")["fwd"].std()
    g["ex"] = g["fwd"] - g["coin"].map(m)
    g["z"] = g["ex"] / g["coin"].map(sd)
    def summ(df, key):
        def f(x):
            n = len(x); mu = x["ex"].mean(); s = x["ex"].std()
            return pd.Series(dict(n=n, mean_ex=mu, mean_z=x["z"].mean(), t=mu/(s/np.sqrt(n)) if n > 2 and s > 0 else np.nan, share_up=(x["fwd"] > 0).mean()))
        return df.groupby(key).apply(f)
    out = {}
    out["by regime"] = summ(g, ["trend", "agit"])
    fa = g[g.trend == "falling"].copy()
    fa["age_q"] = pd.qcut(fa["age"], 5, duplicates="drop")
    out["falling by age quintile"] = summ(fa.dropna(subset=["age"]), "age_q")
    fa["age_q_agit"] = fa["age_q"].astype(str) + "|" + fa["agit"]
    out["falling age x agit"] = summ(fa.dropna(subset=["age"]), ["agit", "age_q"])
    for k in ["p10", "p20", "pos", "vol"]:
        x = fa.dropna(subset=[k]).copy()
        x["q"] = pd.qcut(x[k], 5, duplicates="drop")
        out["falling by " + k + " quintile"] = summ(x, "q")
    al = g.dropna(subset=["p20"]).copy()
    al["q"] = pd.qcut(al["p20"], 5)
    out["all by p20 x trend"] = summ(al, ["trend", "q"])
    # rank correlations in falling
    cc = {}
    for k in ["age", "p5", "p10", "p20", "pos", "vol"]:
        x = fa.dropna(subset=[k, "ex"])
        r, p = stats.spearmanr(x[k], x["ex"])
        cc[k] = dict(n=len(x), spearman=r, p=p)
    out["falling spearman"] = pd.DataFrame(cc).T
    d = pd.DataFrame(daily)
    d["ex"] = d["r"] - d.groupby("coin")["r"].transform("mean")
    out["falling weekday"] = d[d.trend == "falling"].groupby("wd")["ex"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))])
    dd = d[d.trend == "falling"].dropna(subset=["prev"]).copy()
    dd["q"] = pd.qcut(dd["prev"], 5)
    out["falling next day by prev day"] = dd.groupby("q")["ex"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))])
    # book daily on falling
    bk = []
    for coin, wins in data["days"].items():
        for w, dy in wins.items():
            bk.append(dy.assign(coin=coin, w=w))
    bk = pd.concat(bk)
    out["book by window"] = bk.groupby("w")[["book_return", "coin_return"]].agg(["count", "mean"])
    return out
