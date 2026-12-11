def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in (3, 5)}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r1 = c.pct_change()
            sma = c.rolling(20).mean(); sd = r1.rolling(20).std()
            stretch = (c / sma - 1) / sd
            vr = v / v.shift(1).rolling(30).mean()
            n = len(b)
            for h in (3, 5):
                idx = np.arange(0, n - h, h)
                allr[h] += list(c.values[idx + h] / c.values[idx] - 1)
            for i in np.arange(0, n - 3, 3):
                rec = dict(coin=coin, w=w, stretch=stretch.iloc[i], vr=vr.iloc[i],
                           trend=b["regime_trend"].iloc[i], day=str(b["timestamp"].iloc[i])[:10],
                           r1d=r1.iloc[i])
                for h in (3, 5):
                    rec[f"r{h}"] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < n else np.nan
                rows.append(rec)
        drift[coin] = {h: np.mean(allr[h]) for h in allr}
    df = pd.DataFrame(rows)
    for h in (3, 5):
        df[f"x{h}"] = df[f"r{h}"] - df["coin"].map(lambda k: drift[k][h])
    ris = df[df.trend == "rising"].dropna(subset=["stretch", "vr", "x3"]).copy()
    def summ(g, col="x3"):
        g = g.dropna(subset=[col])
        d = g.groupby("day")[col].sum()
        m = g[col].mean(); n = len(g)
        t = m / (d.std(ddof=1) * np.sqrt(len(d)) / n) if len(d) > 2 else np.nan
        return pd.Series(dict(n=n, mean=m, t=t))
    out = {}
    heavy = ris[ris.vr >= 1].copy()
    heavy["sbin"] = pd.cut(heavy.stretch, [-99, 0, 1, 2, 3, 99])
    out["heavy vol by stretch x3"] = heavy.groupby("sbin").apply(summ)
    out["heavy vol by stretch x5"] = heavy.groupby("sbin").apply(lambda g: summ(g, "x5"))
    mod = ris[(ris.vr >= 1) & (ris.vr < 2.5)].copy()
    mod["sbin"] = pd.cut(mod.stretch, [-99, 0, 1, 2, 3, 99])
    out["moderate vol (1-2.5) by stretch x3"] = mod.groupby("sbin").apply(summ)
    out["spearman stretch,x3 heavy"] = stats.spearmanr(heavy.stretch, heavy.x3)[0]
    out["spearman stretch,x3 all rising"] = stats.spearmanr(ris.stretch, ris.x3)[0]
    out["spearman stretch,x3 mod"] = stats.spearmanr(mod.stretch, mod.x3)[0]
    s2 = ris[ris.stretch >= 2].copy()
    s2["vbin"] = pd.cut(s2.vr, [0, 1, 1.5, 2.5, 99])
    out["stretch>=2 by vol x3"] = s2.groupby("vbin").apply(summ)
    out["stretch>=2 by vol x5"] = s2.groupby("vbin").apply(lambda g: summ(g, "x5"))
    early = ris[ris.w.isin([f"w{i}" for i in range(1, 10)])]
    late = ris[~ris.w.isin([f"w{i}" for i in range(1, 10)])]
    for nm, g in (("w1-9", early), ("w10-18", late)):
        gg = g[(g.vr >= 1) & (g.vr < 2.5) & (g.stretch >= 2)]
        out[f"stretch>=2 vol1-2.5 {nm}"] = summ(gg)
        gh = g[(g.vr >= 1) & (g.stretch > 0)]
        out[f"heavy stretch>0 {nm}"] = summ(gh)
    ris["ext"] = ris.vr >= 2.5
    out["extreme vol day return mean"] = ris.groupby("ext")["r1d"].mean()
    return out
