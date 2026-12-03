def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        # normal drift per horizon: grid over all windows
        for h in (3, 5, 10):
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift = np.nanmean(allr) if allr else np.nan
            sd = np.nanstd(allr, ddof=1) if len(allr) > 1 else np.nan
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    rows.append(dict(coin=coin, win=w, h=h,
                        year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                        day=str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                        rc=(b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "calm"),
                        f=b["forecast"].iloc[i],
                        ex=c[i + h] / c[i] - 1 - drift, tot=c[i + h] / c[i] - 1, usd=sd))
    df = pd.DataFrame(rows)
    df = df[df.rc & df.f.notna()]
    def slope_t(d):
        if len(d) < 10 or d.f.std() == 0:
            return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan))
        x = d.f - d.f.mean(); y = d.ex
        b = (x * y).sum() / (x ** 2).sum()
        a = y.mean() - b * d.f.mean()
        res = y - a - b * d.f
        s = (x * res).groupby(d.day).sum()
        se = np.sqrt((s ** 2).sum()) / (x ** 2).sum()
        return pd.Series(dict(n=len(d), slope=b, t=b / se))
    pos = df[df.f > 0]
    out["slope by horizon (f>0)"] = pos.groupby("h").apply(slope_t)
    out["slope by horizon (all rc incl f=0)"] = df.groupby("h").apply(slope_t)
    p5 = pos[pos.h == 5]
    out["h5 by coin"] = p5.groupby("coin").apply(slope_t)
    out["h5 by year"] = p5.groupby("year").apply(slope_t)
    d5 = df[df.h == 5].copy()
    d5["bin"] = pd.cut(d5.f, [-0.1, 0.001, 2, 5, 10, 21])
    out["h5 excess by forecast bin"] = d5.groupby("bin").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_tot=("tot", "mean"),
        t=("ex", lambda s: s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if len(s) > 2 else np.nan))
    for h in (3, 5, 10):
        p = pos[pos.h == h].sort_values("f")
        parts = np.array_split(p, 3)
        out[f"thirds h{h}"] = pd.DataFrame([dict(n=len(q), fmean=q.f.mean(), ex=q.ex.mean(), tot=q.tot.mean()) for q in parts])
    out["h5 f>0 vs f=0 welch"] = str(stats.ttest_ind(d5[d5.f > 0].ex, d5[d5.f == 0].ex, equal_var=False))
    return out
