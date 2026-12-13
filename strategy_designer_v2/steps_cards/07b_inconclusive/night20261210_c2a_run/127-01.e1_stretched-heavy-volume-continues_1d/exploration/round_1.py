def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in (1, 3, 5, 10)}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r1 = c.pct_change()
            sma = c.rolling(20).mean()
            sd = r1.rolling(20).std()
            stretch = (c / sma - 1) / sd
            vr = v / v.shift(1).rolling(30).mean()
            n = len(b)
            for h in (1, 3, 5, 10):
                idx = np.arange(0, n - h, h)
                allr[h] += list(c.values[idx + h] / c.values[idx] - 1)
            idx = np.arange(0, n - 3, 3)
            for i in idx:
                rec = dict(coin=coin, w=w, i=i, stretch=stretch.iloc[i], vr=vr.iloc[i],
                           trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                           fc=b["forecast"].iloc[i], day=str(b["timestamp"].iloc[i])[:10],
                           year=str(b["timestamp"].iloc[i])[:4])
                for h in (1, 3, 5, 10):
                    rec[f"r{h}"] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < n else np.nan
                rows.append(rec)
        drift[coin] = {h: np.mean(allr[h]) for h in allr}
    df = pd.DataFrame(rows)
    for h in (1, 3, 5, 10):
        df[f"x{h}"] = df[f"r{h}"] - df["coin"].map(lambda k: drift[k][h])
    ris = df[(df.trend == "rising")].dropna(subset=["stretch", "vr", "x3"])
    sit = ris[(ris.stretch >= 2) & (ris.vr >= 1)]
    def summ(g, col="x3"):
        d = g.dropna(subset=[col]).groupby("day")[col].sum()
        m = g[col].mean(); n = len(g)
        t = g[col].mean() / (d.std(ddof=1) * np.sqrt(len(d)) / len(g)) if len(d) > 2 else np.nan
        return pd.Series(dict(n=n, mean=m, t=t))
    out = {}
    out["situation all horizons"] = pd.DataFrame({h: summ(sit, f"x{h}") for h in (1, 3, 5, 10)})
    ris = ris.copy()
    ris["sbin"] = pd.cut(ris.stretch, [-99, 0, 1, 2, 2.5, 3, 99])
    ris["vbin"] = pd.cut(ris.vr, [0, 0.7, 1, 1.5, 2.5, 99])
    out["rising by stretch bin"] = ris.groupby("sbin").apply(summ)
    out["rising by volume bin"] = ris.groupby("vbin").apply(summ)
    out["stretch x vol mean x3"] = ris.pivot_table(index="sbin", columns="vbin", values="x3", aggfunc="mean")
    out["stretch x vol count"] = ris.pivot_table(index="sbin", columns="vbin", values="x3", aggfunc="count")
    sit = sit.copy()
    sit["vq"] = pd.qcut(sit.vr, 3, labels=["lowv", "midv", "highv"])
    sit["sq"] = pd.qcut(sit.stretch, 3, labels=["lows", "mids", "highs"])
    out["sit by vol tercile"] = sit.groupby("vq").apply(summ)
    out["sit by stretch tercile"] = sit.groupby("sq").apply(summ)
    out["sit by agitation"] = sit.groupby("agit").apply(summ)
    out["sit by coin"] = sit.groupby("coin").apply(summ)
    out["sit by year"] = sit.groupby("year").apply(summ)
    out["sit by window"] = sit.groupby("w").apply(summ)
    out["spearman stretch,x3"] = stats.spearmanr(sit.stretch, sit.x3)[0]
    out["spearman vr,x3"] = stats.spearmanr(sit.vr, sit.x3)[0]
    out["spearman fc,x3"] = stats.spearmanr(sit.fc, sit.x3, nan_policy="omit")[0]
    return out
