def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            for i in range(0, n - H, H):
                allr.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            # age within window (lower bound)
            age = fa.groupby((~fa).cumsum()).cumsum()
            r1 = c.pct_change()
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            vol10 = r1.rolling(10).std()
            vol60 = r1.rolling(60).std()
            clpos = (c - l) / (h - l).replace(0, np.nan)
            rng = (h - l) / c
            rngrel = rng / rng.rolling(20).mean()
            dd20 = c / c.rolling(20).max() - 1
            lowage = c.rolling(20).apply(lambda x: 19 - np.argmin(x), raw=True)
            vrel = b["volume"] / b["volume"].rolling(20).mean()
            n = len(b)
            for i in range(0, n - H, H):
                if not fa.iloc[i]:
                    continue
                fwd = c.iloc[i + H] / c.iloc[i] - 1
                rows.append(dict(coin=coin, win=w, day=b["timestamp"].iloc[i],
                    fwd=fwd, ex=fwd - drift[coin], age=age.iloc[i], r1=r1.iloc[i], r5=r5.iloc[i],
                    r20=r20.iloc[i], vol10=vol10.iloc[i], volratio=vol10.iloc[i] / vol60.iloc[i] if vol60.iloc[i] else np.nan,
                    clpos=clpos.iloc[i], rngrel=rngrel.iloc[i], dd20=dd20.iloc[i], lowage=lowage.iloc[i],
                    vrel=vrel.iloc[i], wd=pd.Timestamp(b["timestamp"].iloc[i]).weekday(),
                    alloc=b["postRebalance_current_allocation"].iloc[i]))
    df = pd.DataFrame(rows)
    out = {}
    out["n cases by coin"] = df.groupby("coin")["ex"].agg(["count", "mean"])
    out["drift 5d by coin"] = pd.Series(drift)
    res = []
    for f in ["age", "r1", "r5", "r20", "vol10", "volratio", "clpos", "rngrel", "dd20", "lowage", "vrel"]:
        d = df.dropna(subset=[f, "ex"])
        if len(d) < 30: continue
        q = d[f].rank(pct=True)
        lo = d[q <= 1/3]["ex"]; hi = d[q > 2/3]["ex"]
        t = stats.ttest_ind(hi, lo, equal_var=False).statistic
        rho, p = stats.spearmanr(d[f], d["ex"])
        res.append(dict(feat=f, n=len(d), lo_mean=lo.mean(), hi_mean=hi.mean(), t_hi_lo=t, spearman=rho, p=p))
    out["tercile hi-lo of excess 5d"] = pd.DataFrame(res).set_index("feat")
    out["by weekday"] = df.groupby("wd")["ex"].agg(["count", "mean"])
    out["by window"] = df.groupby("win")["ex"].agg(["count", "mean"])
    # whole-book days: book returns in regime by weekday
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            d = d.copy()
            d["wd"] = pd.to_datetime(d["day"]).dt.weekday
            dd.append(d[["wd", "book_return", "coin_return"]])
    dd = pd.concat(dd).dropna()
    out["daily coin ret by weekday (all days)"] = dd.groupby("wd")[["coin_return"]].agg(["count", "mean"])
    out["overall ex mean, t"] = pd.Series({"mean": df["ex"].mean(), "t": stats.ttest_1samp(df["ex"], 0).statistic, "n": len(df)})
    return out
