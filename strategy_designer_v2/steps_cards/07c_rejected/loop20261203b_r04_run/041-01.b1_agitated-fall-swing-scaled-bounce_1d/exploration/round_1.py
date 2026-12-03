def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            allr.append(c.pct_change().dropna())
        drift = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = r / sd
            rng = (b["high"] - b["low"]).astype(float)
            loc = ((c - b["low"]) / rng.replace(0, np.nan))
            r5 = c / c.shift(5) - 1
            n = len(b)
            for h in (1, 2, 3, 5):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, n, h)
                for i in idx:
                    if i + h >= n or not np.isfinite(z.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i,
                        year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                        trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                        z=z.iloc[i], loc=loc.iloc[i], r5=r5.iloc[i] / (sd.iloc[i] * np.sqrt(5)),
                        fwd=fwd.iloc[i], ex=fwd.iloc[i] - h * drift,
                        day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows)
    fa = df[(df.trend == "falling") & (df.ag == "agitated")]
    out = {}
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex=g.ex.mean() * 100,
                              t=g.ex.mean() / (g.ex.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan,
                              hit=(g.fwd > 0).mean()))
    for h in (1, 2, 3, 5):
        s = fa[fa.h == h].copy()
        s["zq"] = pd.qcut(s.z, 5, labels=False)
        out[f"FA h{h} by z quintile"] = s.groupby("zq").apply(summ).join(s.groupby("zq").z.mean().rename("zmean"))
        out[f"FA h{h} corr z vs ex"] = str(stats.spearmanr(s.z, s.ex, nan_policy="omit"))
    s1 = fa[fa.h == 1].copy()
    s1["lq"] = pd.qcut(s1["loc"], 5, labels=False, duplicates="drop")
    out["FA h1 by close location quintile"] = s1.groupby("lq").apply(summ)
    s1["r5q"] = pd.qcut(s1["r5"], 5, labels=False)
    out["FA h1 by 5d scaled return quintile"] = s1.groupby("r5q").apply(summ)
    down = s1[s1.z < 0]
    out["FA h1 down days by coin"] = down.groupby("coin").apply(summ)
    out["FA h1 down days by year"] = down.groupby("year").apply(summ)
    out["FA h1 strong down (z<-1.5) by coin"] = s1[s1.z < -1.5].groupby("coin").apply(summ)
    oth = df[(df.h == 1) & ~((df.trend == "falling") & (df.ag == "agitated"))].copy()
    oth["zq"] = pd.qcut(oth.z, 5, labels=False)
    out["other regimes h1 by z quintile"] = oth.groupby("zq").apply(summ)
    return out
