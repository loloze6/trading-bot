def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        drift, sd = {}, {}
        for H in (3, 5, 10):
            g = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - H, H)
                g.extend(list(c[idx + H] / c[idx] - 1))
            drift[H] = np.mean(g); sd[H] = np.std(g, ddof=1)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; r = c.pct_change()
            vol20 = r.rolling(20).std()
            z5 = (c / c.shift(5) - 1) / (vol20 * np.sqrt(5))
            z20 = (c / c.shift(20) - 1) / (vol20 * np.sqrt(20))
            ret20 = c / c.shift(20) - 1
            ca = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            yr = pd.to_datetime(df["timestamp"]).dt.year
            n = len(df)
            for H in (3, 5, 10):
                for i in range(0, n - H, H):
                    if not ca.iloc[i] or np.isnan(z5.iloc[i]) or np.isnan(ret20.iloc[i]):
                        continue
                    rows.append(dict(H=H, coin=coin, win=w, year=yr.iloc[i], z5=z5.iloc[i], z20=z20.iloc[i],
                                     ret20=ret20.iloc[i], ex=c.iloc[i + H] / c.iloc[i] - 1 - drift[H],
                                     s=(c.iloc[i + H] / c.iloc[i] - 1 - drift[H]) / sd[H]))
    d = pd.DataFrame(rows)
    out = {}
    sl = {}
    for H in (3, 5, 10):
        dh = d[d.H == H]
        for name, sub in [("all", dh), ("z5neg", dh[dh.z5 < 0]), ("z5neg_r20neg", dh[(dh.z5 < 0) & (dh.ret20 < 0)]),
                          ("z20neg", dh[dh.z20 < 0])]:
            for x in ("z5", "z20"):
                s = sub[[x, "ex"]].dropna()
                if len(s) > 5:
                    lr = stats.linregress(s[x], s["ex"])
                    sl[(H, name, x)] = (len(s), round(lr.slope * 100, 3), round(lr.slope / lr.stderr, 2),
                                        round(100 * s["ex"].mean(), 2),
                                        round(s["ex"].mean() / (s["ex"].std(ddof=1) / np.sqrt(len(s))), 2))
    out["slopes"] = pd.DataFrame(sl, index=["n", "slope%", "t", "meanex%", "t_mean"]).T
    d5 = d[d.H == 5].copy()
    d5["z5q"] = pd.qcut(d5["z5"], 5)
    out["H5_by_z5_quintile"] = d5.groupby("z5q", observed=True)["ex"].agg(
        n="count", mean=lambda x: round(100 * x.mean(), 2),
        t=lambda x: round(x.mean() / (x.std(ddof=1) / np.sqrt(len(x))), 2))
    d5["z20q"] = pd.qcut(d5["z20"], 5)
    out["H5_by_z20_quintile"] = d5.groupby("z20q", observed=True)["ex"].agg(
        n="count", mean=lambda x: round(100 * x.mean(), 2),
        t=lambda x: round(x.mean() / (x.std(ddof=1) / np.sqrt(len(x))), 2))
    neg = d5[d5.z5 < 0]
    out["H5_z5neg_by_coin"] = neg.groupby("coin")["ex"].agg(n="count", mean=lambda x: round(100 * x.mean(), 2))
    out["H5_z5neg_by_year"] = neg.groupby("year")["ex"].agg(n="count", mean=lambda x: round(100 * x.mean(), 2))
    out["H5_z5neg_corr_by_year"] = neg.groupby("year").apply(lambda g: round(g["z5"].corr(g["ex"]), 2) if len(g) > 3 else np.nan)
    return out
