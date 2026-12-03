def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            allr.append(c.pct_change().dropna())
        drift = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = r / sd
            rng = (b["high"] - b["low"]).astype(float)
            loc = (c - b["low"]) / rng.replace(0, np.nan)
            f = pd.to_numeric(b["forecast"], errors="coerce")
            pos = pd.to_numeric(b["postRebalance_current_allocation"], errors="coerce")
            n = len(b)
            for i in range(n - 1):
                rows.append(dict(coin=coin, w=w, i=i, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                    trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                    z=z.iloc[i], r=r.iloc[i], loc=loc.iloc[i], f=f.iloc[i], pos=pos.iloc[i],
                    ex1=c.iloc[i+1]/c.iloc[i]-1-drift,
                    ex2=(c.iloc[i+2]/c.iloc[i+1]-1-drift) if i+2 < n else np.nan,
                    day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows)
    fa = df[(df.trend == "falling") & (df.ag == "agitated") & df.z.notna()].copy()
    out = {}
    def tday(g, col):
        s = g.groupby("day")[col].apply(lambda x: (x - g[col].mean()).sum())
        se = np.sqrt((s**2).sum()) if len(s) > 1 else np.nan
        return g[col].mean() / (se / len(g)) if se else np.nan
    def summ(g, col="ex1"):
        g = g.dropna(subset=[col])
        return pd.Series(dict(n=len(g), days=g.day.nunique(), mean=g[col].mean()*100, t_day=tday(g, col),
                              hit=(g[col] > 0).mean()))
    down = fa[fa.z < 0].copy()
    out["FA down: corr z vs forecast"] = float(down[["z","f"]].corr().iloc[0,1])
    out["FA down: share forecast>0"] = float((down.f > 0).mean())
    down["fq"] = pd.qcut(down.f.rank(method="first"), 4, labels=False)
    out["FA down by recorded forecast quartile"] = down.groupby("fq").apply(summ).join(down.groupby("fq")[["f","z"]].mean())
    down["zq"] = pd.qcut(down.z, 4, labels=False)
    out["FA down by z quartile"] = down.groupby("zq").apply(summ).join(down.groupby("zq")[["z","f","pos"]].mean())
    out["FA down by z quartile, day after (ex2)"] = down.groupby("zq").apply(lambda g: summ(g, "ex2"))
    down["lowc"] = down["loc"] < 0.5
    out["FA down z x low-close"] = down.groupby(["zq","lowc"]).apply(summ)
    down["dz"] = down.z.clip(upper=0) * -1
    out["FA down: grade (z*loc) spearman"] = str(stats.spearmanr(down.z, down.ex1, nan_policy="omit"))
    out["FA down by window"] = down.groupby("w").apply(summ)
    out["FA down z<median by window"] = down[down.zq <= 1].groupby("w").apply(summ)
    out["FA up days by z quartile"] = (lambda u: u.groupby(pd.qcut(u.z, 4, labels=False)).apply(summ))(fa[fa.z > 0])
    nf = df[~((df.trend == "falling") & (df.ag == "agitated")) & (df.z < 0)].copy()
    nf["zq"] = pd.qcut(nf.z, 4, labels=False)
    out["other regimes down by z quartile"] = nf.groupby("zq").apply(summ)
    return out
