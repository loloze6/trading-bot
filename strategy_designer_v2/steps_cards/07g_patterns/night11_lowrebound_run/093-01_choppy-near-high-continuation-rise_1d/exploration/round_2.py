def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; out = {}
    rc = []
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            rc.append(df["regime"].astype(str).value_counts().rename(coin + "_" + w))
            c = df["close"].astype(float).values; n = len(c)
            hi30 = pd.Series(c).rolling(30, min_periods=30).max().values
            dist = c / hi30 - 1
            dr = np.r_[np.nan, c[1:] / c[:-1] - 1]
            vol30 = pd.Series(dr).rolling(30, min_periods=20).std().values
            r5 = np.full(n, np.nan); r5[5:] = c[5:] / c[:-5] - 1
            r10 = np.full(n, np.nan); r10[10:] = c[10:] / c[:-10] - 1
            dcol = "debug_info.components.dist_high.last_history_value"
            rec = df[dcol].notna().values if dcol in df else np.zeros(n, bool)
            ts = pd.to_datetime(df["timestamp"])
            for i in range(0, n - 5, 5):
                rows.append(dict(coin=coin, w=w, day=str(ts.iloc[i])[:10], yr=ts.iloc[i].year,
                                 fwd=c[i+5]/c[i]-1, dist=dist[i], r5=r5[i], r10=r10[i],
                                 vol=vol30[i], rec=rec[i], reg=str(df["regime"].iloc[i]),
                                 pos=df["postRebalance_current_allocation"].iloc[i]))
    out["regime_counts"] = pd.concat(rc, axis=1).fillna(0).sum(axis=1)
    g = pd.DataFrame(rows)
    g["ex"] = g["fwd"] - g.groupby("coin")["fwd"].transform("mean")
    g["usual"] = g.groupby("coin")["fwd"].transform("std")
    g["str"] = g["ex"] / g["usual"]
    g["exc"] = g["ex"].clip(g["ex"].quantile(0.01), g["ex"].quantile(0.99))
    g["r5s"] = g["r5"] / (g["vol"] * np.sqrt(5))
    out["rec_vs_regime"] = pd.crosstab(g["rec"], g["reg"])
    def daytstat(s, xcol, ycol="str"):
        s = s.dropna(subset=[xcol, ycol])
        x = s[xcol] - s[xcol].mean(); y = s[ycol]
        b = (x * y).sum() / (x * x).sum()
        e = y - y.mean() - b * x
        cl = (x * e).groupby(s["day"]).sum()
        se = np.sqrt((cl ** 2).sum()) / (x * x).sum()
        rho = stats.spearmanr(s[xcol], s[ycol])[0]
        return pd.Series(dict(slope=b, t_day=b / se, spearman=rho, n=len(s), days=s["day"].nunique()))
    res = {}
    for nm, sub in [("prof", g[g.rec]), ("notprof", g[~g.rec]), ("all", g)]:
        for x in ["dist", "r5", "r5s", "r10"]:
            res[nm + "_" + x] = daytstat(sub, x)
    out["slopes_on_strength"] = pd.DataFrame(res).T.round(4)
    # robust quintiles in profile, clipped excess and median
    p = g[g.rec].dropna(subset=["r5s"]).copy()
    p["b"] = pd.qcut(p["r5s"].rank(method="first"), 5, labels=False)
    out["prof_r5s_q"] = p.groupby("b").agg(lo=("r5s","min"), hi=("r5s","max"),
        clip_mean=("exc","mean"), med=("ex","median"), strength=("str","mean"), n=("ex","size")).round(4)
    p2 = g[g.rec].dropna(subset=["dist"]).copy()
    p2["b"] = pd.qcut(p2["dist"].rank(method="first"), 5, labels=False)
    out["prof_dist_q"] = p2.groupby("b").agg(lo=("dist","min"), hi=("dist","max"),
        clip_mean=("exc","mean"), med=("ex","median"), strength=("str","mean"), n=("ex","size")).round(4)
    # per-coin and per-year sign of r5s slope in profile
    pc = {}
    for coin, s in g[g.rec].groupby("coin"):
        if s["r5s"].notna().sum() > 15:
            pc[coin] = daytstat(s, "r5s")
    out["prof_r5s_by_coin"] = pd.DataFrame(pc).T.round(3)
    py = {}
    for y, s in g[g.rec].groupby("yr"):
        if s["r5s"].notna().sum() > 15:
            py[y] = daytstat(s, "r5s")
    out["prof_r5s_by_year"] = pd.DataFrame(py).T.round(3)
    # weekday by year
    dd = []
    for coin, wins in data["days"].items():
        for w, df in wins.items():
            d = df.copy(); d["coin"] = coin; dd.append(d)
    D = pd.concat(dd)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    D["yr"] = pd.to_datetime(D["day"]).dt.year
    D["cex"] = D["coin_return"] - D.groupby("coin")["coin_return"].transform("mean")
    D["monTue"] = D["wd"].isin([0, 1])
    out["montue_by_year"] = D.groupby(["yr", "monTue"])["cex"].mean().unstack().round(5)
    # book's largest days: share of gains from long vs short
    return out
