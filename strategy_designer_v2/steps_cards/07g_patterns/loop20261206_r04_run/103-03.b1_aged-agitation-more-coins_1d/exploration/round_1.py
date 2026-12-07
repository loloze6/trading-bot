def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            n = len(b)
            fwd5 = c.shift(-5) / c - 1
            fwd1 = c.shift(-1) / c - 1
            r1 = c / c.shift(1) - 1
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            hi20 = c.rolling(20).max()
            dd20 = c / hi20 - 1
            rng = (b["high"] - b["low"]) / c
            clv = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            vol20 = r1.rolling(20).std()
            rngz = rng / rng.rolling(20).mean()
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            # run length of falling agitated inside window
            run = np.zeros(n); cnt = 0
            for i in range(n):
                cnt = cnt + 1 if fa.iloc[i] else 0
                run[i] = cnt
            # days since 20d low
            lowpos = c.rolling(20).apply(lambda x: len(x) - 1 - np.argmin(x), raw=True)
            # volume ratio
            vr = b["volume"] / b["volume"].rolling(20).mean()
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n, 5):
                if not fa.iloc[i] or np.isnan(fwd5.iloc[i]):
                    continue
                rows.append(dict(coin=coin, w=w, day=ts.iloc[i].normalize(), fwd5=fwd5.iloc[i],
                                 r1=r1.iloc[i], r5=r5.iloc[i], r20=r20.iloc[i], dd20=dd20.iloc[i],
                                 clv=clv.iloc[i], rngz=rngz.iloc[i], vol20=vol20.iloc[i], run=run[i],
                                 lowpos=lowpos.iloc[i], vr=vr.iloc[i], wd=ts.iloc[i].dayofweek,
                                 year=ts.iloc[i].year))
    df = pd.DataFrame(rows)
    # drift per coin: all grid
    drift = {}
    for coin, wins in data["bars"].items():
        v = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            idx = np.arange(0, len(c) - 5, 5)
            v += list(c.values[idx + 5] / c.values[idx] - 1)
        drift[coin] = np.mean(v)
    df["ex"] = df["fwd5"] - df["coin"].map(drift)
    out = {}
    out["n cases, days"] = f"{len(df)}, {df['day'].nunique()}, mean ex {df['ex'].mean():.4f}, drift mean {np.mean(list(drift.values())):.4f}"
    feats = ["r1", "r5", "r20", "dd20", "clv", "rngz", "vol20", "run", "lowpos", "vr"]
    res = []
    for f in feats:
        d = df.dropna(subset=[f, "ex"])
        rho, p = stats.spearmanr(d[f], d["ex"])
        q = pd.qcut(d[f].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        g = d.groupby(q)["ex"].mean()
        t = stats.ttest_ind(d.loc[q == "hi", "ex"], d.loc[q == "lo", "ex"], equal_var=False)[0]
        res.append(dict(feat=f, n=len(d), rho=rho, p=p, lo=g["lo"], mid=g["mid"], hi=g["hi"], t_hi_lo=t))
    out["features vs 5d excess"] = pd.DataFrame(res).round(4)
    out["by weekday"] = df.groupby("wd")["ex"].agg(["count", "mean"]).round(4)
    out["by year"] = df.groupby("year")["ex"].agg(["count", "mean"]).round(4)
    out["by coin"] = df.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    # book daily by weekday in regime days
    dr = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            d = d.copy()
            d["wd"] = pd.to_datetime(d["day"]).dt.dayofweek
            dr.append(d[["wd", "book_return", "coin_return"]])
    dr = pd.concat(dr).dropna()
    out["book days by weekday"] = dr.groupby("wd")[["book_return", "coin_return"]].mean().round(5)
    return out
