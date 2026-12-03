def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    allret = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            v = b["volume"].astype(float).values
            n = len(b)
            s = pd.Series(c)
            r1 = s.pct_change()
            r5 = s / s.shift(5) - 1
            r10 = s / s.shift(10) - 1
            r20 = s / s.shift(20) - 1
            hi20 = s.rolling(20).max()
            lo20 = s.rolling(20).min()
            pos20 = (s - lo20) / (hi20 - lo20)
            vol20 = r1.rolling(20).std()
            vol5 = r1.rolling(5).std()
            vs = pd.Series(v)
            vr = vs.rolling(30).mean() / vs.shift(30).rolling(30).mean()
            vr5 = vs.rolling(5).mean() / vs.shift(5).rolling(30).mean()
            rng = (b["high"] - b["low"]) / b["close"]
            clpos = (b["close"] - b["low"]) / (b["high"] - b["low"])
            for i in range(0, n - H, H):
                f = c[i + H] / c[i] - 1
                allret.append((coin, f))
                if b.loc[i, "regime_trend"] == "rising" and b.loc[i, "regime_agitation"] == "agitated":
                    rows.append(dict(coin=coin, w=w, wd=pd.Timestamp(b.loc[i, "timestamp"]).weekday(),
                        f=f, r1=r1[i], r5=r5[i], r10=r10[i], r20=r20[i], pos20=pos20[i],
                        vol20=vol20[i], volratio=vol5[i] / vol20[i] if vol20[i] else np.nan,
                        vr=vr[i], vr5=vr5[i], rng=rng[i] / vol20[i] if vol20[i] else np.nan,
                        clpos=clpos[i], fc=b.loc[i, "forecast"], year=pd.Timestamp(b.loc[i, "timestamp"]).year))
    d = pd.DataFrame(rows)
    a = pd.DataFrame(allret, columns=["coin", "f"])
    drift = a.groupby("coin")["f"].mean()
    d["ex"] = d["f"] - d["coin"].map(drift)
    out = {}
    out["n cases"] = len(d)
    out["mean ex fwd10 in RA"] = d["ex"].mean()
    out["t mean ex"] = stats.ttest_1samp(d["ex"].dropna(), 0).statistic
    feats = ["r1", "r5", "r10", "r20", "pos20", "vol20", "volratio", "vr", "vr5", "rng", "clpos"]
    res = []
    for ft in feats:
        x = d[[ft, "ex"]].dropna()
        if len(x) < 20: continue
        rho, p = stats.spearmanr(x[ft], x["ex"])
        q = pd.qcut(x[ft], 3, labels=False, duplicates="drop")
        m = x.groupby(q)["ex"].mean()
        res.append(dict(feat=ft, n=len(x), rho=rho, p=p, lowT=m.iloc[0], midT=m.iloc[1] if len(m) > 2 else np.nan, highT=m.iloc[-1]))
    out["feature terciles ex fwd10"] = pd.DataFrame(res)
    out["by coin"] = d.groupby("coin")["ex"].agg(["count", "mean"])
    out["by year"] = d.groupby("year")["ex"].agg(["count", "mean"])
    out["by window"] = d.groupby("w")["ex"].agg(["count", "mean"])
    return out
