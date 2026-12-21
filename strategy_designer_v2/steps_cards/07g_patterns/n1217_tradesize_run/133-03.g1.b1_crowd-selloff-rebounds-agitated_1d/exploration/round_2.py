def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; r = c.pct_change()
            vol = r.rolling(30, min_periods=20).std()
            tc = b["trade_count"].astype(float)
            v = b["volume"].astype(float)
            sz = v / tc.replace(0, np.nan)
            b["cr"] = tc / tc.shift(1).rolling(30, min_periods=20).mean()
            b["sr"] = sz / sz.shift(1).rolling(30, min_periods=20).mean()
            b["vr"] = v / v.shift(1).rolling(30, min_periods=20).mean()
            b["z"] = r / vol.shift(1)
            b["f2"] = c.shift(-2) / c - 1
            b["f3"] = c.shift(-3) / c - 1
            b["pos"] = np.arange(len(b)); b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin","win","pos","z","cr","sr","vr","f2","f3","day","yr","regime_trend","regime_agitation"]])
    d = pd.concat(rows, ignore_index=True)
    g = d[d.pos % 2 == 0].copy()
    drift = g.groupby("coin")["f2"].mean()
    g["u2"] = g["f2"] - g["coin"].map(drift)
    g = g.dropna(subset=["u2","z","cr","sr","vr"])
    out = {}
    def pooled_t(df, col="u2"):
        s = df.groupby("day")[col].sum()
        n = len(df); m = df[col].mean()
        dev = df.groupby("day")[col].apply(lambda x: (x - m).sum())
        se = np.sqrt((dev**2).sum()) / n
        return m, m/se if se > 0 else np.nan, n, df.day.nunique()
    dn = g[g.z < 0].copy()
    dn["crq"] = pd.qcut(dn.cr, 5, labels=False)
    res = []
    for k, s in dn.groupby("crq"):
        m, t, n, nd = pooled_t(s); res.append((k, round(s.cr.mean(),2), round(m,4), round(t,2), n, nd))
    out["down days: u2 by count-ratio quintile"] = pd.DataFrame(res, columns=["q","cr_mean","mean","t","n","days"])
    res = []
    for (a, k), s in dn.groupby(["regime_agitation","crq"]):
        m, t, n, nd = pooled_t(s); res.append((a, k, round(m,4), round(t,2), n))
    out["down days: count quintile x agitation"] = pd.DataFrame(res, columns=["agit","q","mean","t","n"])
    # graded score: -z * (cr-1)+, regression in down days
    dn["sc"] = (-dn.z) * (dn.cr - 1).clip(lower=0)
    dn["sc2"] = (-dn.z) * (dn.cr - 1).clip(lower=0) * (1 - dn.sr).clip(lower=0)
    reg = {}
    for col in ["cr","sr","vr","sc","sc2"]:
        sl = stats.linregress(dn[col], dn.u2); reg[col] = (round(sl.slope,5), round(sl.slope/sl.stderr,2))
    out["down days: slope of u2 on each (slope, t)"] = pd.DataFrame(reg, index=["slope","t"]).T
    # multivariate on down days
    X = np.column_stack([np.ones(len(dn)), dn.cr.clip(upper=4), dn.sr.clip(upper=3), -dn.z])
    beta, *_ = np.linalg.lstsq(X, dn.u2.values, rcond=None)
    resid = dn.u2.values - X @ beta
    s2 = resid.var(ddof=4); cov = s2 * np.linalg.inv(X.T @ X)
    out["down days multivar u2 ~ cr + sr + (-z)"] = pd.DataFrame({"beta": beta.round(5), "t": (beta/np.sqrt(np.diag(cov))).round(2)}, index=["c","cr","sr","-z"])
    # top count quintile down days by window/year and coin
    top = dn[dn.crq >= 3]
    out["top count down days by year"] = top.groupby("yr").u2.agg(["mean","count"]).round(4)
    out["top count down days by coin"] = top.groupby("coin").u2.agg(["mean","count"]).round(4)
    # up days high count: continuation?
    up = g[g.z > 0].copy(); up["crq"] = pd.qcut(up.cr, 5, labels=False)
    res = []
    for k, s in up.groupby("crq"):
        m, t, n, nd = pooled_t(s); res.append((k, round(m,4), round(t,2), n))
    out["up days: u2 by count quintile"] = pd.DataFrame(res, columns=["q","mean","t","n"])
    # volume ratio vs count ratio on down days
    dn["vrq"] = pd.qcut(dn.vr, 5, labels=False)
    res = []
    for k, s in dn.groupby("vrq"):
        m, t, n, nd = pooled_t(s); res.append((k, round(m,4), round(t,2), n))
    out["down days: u2 by volume-ratio quintile"] = pd.DataFrame(res, columns=["q","mean","t","n"])
    return out
