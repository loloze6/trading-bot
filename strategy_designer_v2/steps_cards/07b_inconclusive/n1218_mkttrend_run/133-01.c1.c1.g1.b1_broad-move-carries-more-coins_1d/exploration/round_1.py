def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            oc = [col for col in b.columns if col.startswith("other_close_")]
            lr = np.log(b[oc].astype(float)).diff()
            own = np.log(pd.Series(c)).diff()
            allr = pd.concat([lr, own.rename("own")], axis=1)
            mkt1 = allr.mean(axis=1)
            mkt3 = mkt1.rolling(3).sum()
            breadth3 = (allr.rolling(3).sum() > 0).sum(axis=1) / allr.rolling(3).sum().notna().sum(axis=1).replace(0, np.nan)
            own3 = own.rolling(3).sum()
            n = len(b)
            for i in range(0, n, 3):
                rec = dict(coin=coin, w=w, i=i, fc=b["forecast"].iloc[i], tr=b["regime_trend"].iloc[i],
                           ag=b["regime_agitation"].iloc[i], day=str(b["timestamp"].iloc[i])[:10],
                           year=str(b["timestamp"].iloc[i])[:4], mkt3=mkt3.iloc[i], own3=own3.iloc[i],
                           br=breadth3.iloc[i])
                for h in (1, 3, 5, 10):
                    rec[f"r{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    for h in (1, 3, 5, 10):
        df[f"u{h}"] = df[f"r{h}"] - df.groupby("coin")[f"r{h}"].transform("mean")
    cs = df[(df.tr == "rising") & (df.fc != 0) & df.r3.notna()].copy()
    cs["v"] = cs.fc / 10 * cs.u3
    cs["gap"] = cs.mkt3 - cs.own3  # positive: coin lagged a rise
    cs["lagside"] = np.where(np.sign(cs.gap) == np.sign(cs.mkt3), "lagged", "led")

    def ct(g, col="v"):
        g = g.dropna(subset=[col])
        if len(g) < 5: return pd.Series(dict(n=len(g), mean=np.nan, t=np.nan))
        d = g.groupby("day")[col].sum()
        m = g[col].mean(); G = len(d); n = len(g)
        se = np.sqrt(G / (G - 1) * ((d - g.groupby("day")[col].count() * m) ** 2).sum()) / n
        return pd.Series(dict(n=n, days=G, mean=m, t=m / se))
    out = {}
    out["all"] = ct(cs).to_frame().T
    cs["side"] = np.where(cs.fc > 0, "long", "short")
    out["by side"] = cs.groupby("side").apply(ct)
    out["by agitation"] = cs.groupby("ag").apply(ct)
    out["by year"] = cs.groupby("year").apply(ct)
    out["by coin"] = cs.groupby("coin").apply(ct)
    cs["fq"] = pd.qcut(cs.fc.abs(), 4, labels=False, duplicates="drop")
    out["by |forecast| quartile"] = cs.groupby("fq").apply(ct)
    out["by lag side"] = cs.groupby("lagside").apply(ct)
    cs["bq"] = pd.qcut((cs.br - 0.5).abs(), 3, labels=False, duplicates="drop")
    out["by breadth tercile"] = cs.groupby("bq").apply(ct)
    hz = {}
    for h in (1, 5, 10):
        cs[f"v{h}"] = cs.fc / 10 * cs[f"u{h}"]
        hz[h] = ct(cs, f"v{h}")
    out["other horizons"] = pd.DataFrame(hz).T
    # laggard gap as forecast: sign(mkt3)*gap scaled
    cs["gapv"] = np.sign(cs.mkt3) * cs.gap.clip(lower=None) 
    cs["lagv"] = cs.gap * cs.u3 / cs.gap.abs().mean()
    out["gap-weighted 3d"] = ct(cs, "lagv").to_frame().T
    cs["lagv5"] = cs.gap * cs.u5 / cs.gap.abs().mean()
    out["gap-weighted 5d"] = ct(cs, "lagv5").to_frame().T
    out["corr fc vs u3, spearman"] = float(stats.spearmanr(cs.fc, cs.u3).correlation)
    return out
