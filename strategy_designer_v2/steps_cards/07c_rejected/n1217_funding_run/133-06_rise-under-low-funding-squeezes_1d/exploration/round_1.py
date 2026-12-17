def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            f = b["funding_rate"].astype(float)
            rec = b.get("debug_info.components.funding_gap.last_history_value")
            gap = f.rolling(90, min_periods=20).mean().shift(1) - f
            r1 = c.pct_change()
            r5d = c / c.shift(5) - 1
            n = len(b)
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, day=str(b["timestamp"].iloc[i])[:10],
                                     year=str(b["timestamp"].iloc[i])[:4],
                                     fwd=fwd.iloc[i], gap=gap.iloc[i], fr=f.iloc[i], r1=r1.iloc[i], r5=r5d.iloc[i],
                                     rec=(rec.iloc[i] if rec is not None else np.nan),
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["u"] = d["fwd"] - d["drift"]
    out = {}
    def tstat(x):
        x = x.dropna()
        return pd.Series(dict(n=len(x), mean=x.mean(), t=x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan))
    dd = d.dropna(subset=["gap", "r1"]).copy()
    dd["gq"] = dd.groupby("h")["gap"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["by gap quintile (q4=funding far below) x h"] = dd.groupby(["h", "gq"])["u"].apply(tstat).unstack()
    dd["up"] = dd["r1"] > 0
    out["h3 by rise day x gap>0"] = dd[dd.h == 3].groupby(["up", dd["gap"] > 0])["u"].apply(tstat).unstack()
    s3 = dd[(dd.h == 3)]
    sit = s3[(s3.up) & (s3.gap > 0)]
    out["situation h3 by coin"] = sit.groupby("coin")["u"].apply(tstat).unstack()
    out["situation h3 by window"] = sit.groupby("w")["u"].apply(tstat).unstack()
    out["situation h3 by trend"] = sit.groupby("trend")["u"].apply(tstat).unstack()
    out["situation h3 by agit"] = sit.groupby("agit")["u"].apply(tstat).unstack()
    out["all h3 by trend x gap sign"] = s3.groupby(["trend", s3.gap > 0])["u"].apply(tstat).unstack()
    out["corr gap vs u by h (spearman)"] = dd.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g.gap, g.u)[:2], index=["rho", "p"]))
    out["fr quintile x h"] = dd.assign(fq=dd.groupby("h")["fr"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))).groupby(["h", "fq"])["u"].apply(tstat).unstack()
    out["corr gap vs past r5 (h3)"] = float(s3[["gap", "r5"]].corr().iloc[0, 1])
    return out
