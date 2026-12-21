def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(pd.Series(c).pct_change().dropna().values)
        mu = np.concatenate(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std().shift(1)
            z = r / sd
            n = len(b)
            for h in (1, 2, 3, 5):
                fwd = c.shift(-h) / c - 1 - mu * h
                for i in range(0, n, h):
                    if np.isnan(z.iloc[i]) or np.isnan(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, win=w, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     h=h, z=z.iloc[i], ex=fwd.iloc[i],
                                     trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    d = pd.DataFrame(rows)
    d["bin"] = pd.cut(d["z"], [-np.inf, -3, -2, -1, -0.5, 0, 0.5, 1, 2, 3, np.inf])
    def agg(g):
        m = g["ex"].mean(); s = g["ex"].std(); n = len(g)
        return pd.Series({"n": n, "mean%": 100*m, "t": m/(s/np.sqrt(n)) if n > 1 and s > 0 else np.nan})
    ch = d[d.trend == "choppy"]
    out = {}
    out["choppy_by_bin_h1"] = ch[ch.h == 1].groupby("bin").apply(agg)
    out["choppy_by_bin_h3"] = ch[ch.h == 3].groupby("bin").apply(agg)
    out["choppy_by_bin_h5"] = ch[ch.h == 5].groupby("bin").apply(agg)
    out["other_trend_by_bin_h1"] = d[(d.h == 1) & (d.trend.isin(["rising", "falling"]))].groupby("bin").apply(agg)
    dd = ch[(ch.h == 1) & (ch.z < -1)]
    out["choppy_z<-1_h1_by_agitation"] = dd.groupby("ag").apply(agg)
    out["choppy_z<-1_h1_by_coin"] = dd.groupby("coin").apply(agg)
    out["choppy_z<-1_h1_by_year"] = dd.groupby("year").apply(agg)
    uu = ch[(ch.h == 1) & (ch.z > 1)]
    out["choppy_z>1_h1_by_agitation"] = uu.groupby("ag").apply(agg)
    # slopes on down days
    res = {}
    for h in (1, 2, 3, 5):
        g = ch[(ch.h == h) & (ch.z < 0)]
        x = -g["z"].values; y = g["ex"].values
        X = np.column_stack([np.ones_like(x), x, x**2])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(y) - 3)
        lr = stats.linregress(x, y)
        res[f"h{h}"] = {"n": len(y), "lin_slope%": 100*lr.slope, "lin_t": lr.slope/lr.stderr,
                        "quad_x2%": 100*beta[2], "quad_t": beta[2]/np.sqrt(cov[2, 2])}
    out["choppy_down_slopes"] = pd.DataFrame(res).T
    # full-z slope (both sides) choppy
    res2 = {}
    for h in (1, 3, 5):
        g = ch[ch.h == h]
        lr = stats.linregress(g["z"], g["ex"])
        res2[f"h{h}"] = {"n": len(g), "slope%": 100*lr.slope, "t": lr.slope/lr.stderr}
    out["choppy_all_slope_on_z"] = pd.DataFrame(res2).T
    return out
