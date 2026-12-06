def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    allgrid = {}
    for coin, wins in data["bars"].items():
        g_all = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            fwd = c.shift(-H) / c - 1
            idx = np.arange(0, len(b), H)
            g_all.append(fwd.iloc[idx].dropna())
            # features
            r1 = c.pct_change()
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            lo20 = b["low"].rolling(20).min(); hi20 = b["high"].rolling(20).max()
            pos20 = (c - lo20) / (hi20 - lo20)
            rng = (b["high"] - b["low"]) / c
            rngr = rng / rng.rolling(20).mean()
            clv = (c - b["low"]) / (b["high"] - b["low"])
            vol20 = r1.rolling(20).std()
            volr = b["volume"] / b["volume"].rolling(20).mean()
            # days since 20-day low
            dsl = b["low"].rolling(20).apply(lambda x: len(x) - 1 - np.argmin(x), raw=True)
            age = b.get("debug_info.components.below_ma_age.last_history_value")
            fz = (r1 / vol20)
            rz5 = r5 / (vol20 * np.sqrt(5))
            ts = pd.to_datetime(b["timestamp"])
            inreg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            for i in idx:
                if i + H >= len(b) or not inreg.iloc[i]:
                    continue
                rows.append(dict(coin=coin, win=w, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                 wd=ts.iloc[i].weekday(), fwd=fwd.iloc[i],
                                 age=(-age.iloc[i] if age is not None else np.nan),
                                 r1=r1.iloc[i], r5=r5.iloc[i], r20=r20.iloc[i], pos20=pos20.iloc[i],
                                 rngr=rngr.iloc[i], clv=clv.iloc[i], vol20=vol20.iloc[i], volr=volr.iloc[i],
                                 dsl=dsl.iloc[i], fz=fz.iloc[i], rz5=rz5.iloc[i]))
        allgrid[coin] = pd.concat(g_all)
    df = pd.DataFrame(rows)
    drift = {k: v.mean() for k, v in allgrid.items()}
    df["ex"] = df["fwd"] - df["coin"].map(drift)
    out = {}
    out["n cases, days, mean ex %, t"] = f"{len(df)}, {df['day'].nunique()}, {df['ex'].mean()*100:.2f}, {stats.ttest_1samp(df['ex'],0).statistic:.2f}"
    res = []
    for f in ["age", "r1", "r5", "r20", "pos20", "rngr", "clv", "vol20", "volr", "dsl", "fz", "rz5"]:
        d = df[[f, "ex", "day"]].dropna()
        if len(d) < 30:
            continue
        rho, p = stats.spearmanr(d[f], d["ex"])
        sl = stats.linregress(d[f], d["ex"])
        q = pd.qcut(d[f].rank(method="first"), 3, labels=False)
        m = d.groupby(q)["ex"].mean() * 100
        res.append(dict(feat=f, n=len(d), rho=round(rho, 3), p=round(p, 3), slope_t=round(sl.slope / sl.stderr, 2),
                        lo=round(m.iloc[0], 2), mid=round(m.iloc[1], 2), hi=round(m.iloc[2], 2)))
    out["features vs excess 5d (terciles %)"] = pd.DataFrame(res)
    out["by coin"] = df.groupby("coin")["ex"].agg(["count", "mean"])
    out["by window"] = df.groupby("win")["ex"].agg(["count", "mean"])
    out["by weekday"] = df.groupby("wd")["ex"].agg(["count", "mean"])
    out["by year"] = df.groupby("year")["ex"].agg(["count", "mean"])
    return out
