def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (1, 2, 3, 5):
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            r = pd.Series(c).pct_change()
            sd = r.rolling(30, min_periods=20).std()
            sf = (-r).clip(lower=0) / sd
            ts = pd.to_datetime(b["timestamp"])
            for h in (1, 2, 3, 5):
                for i in range(0, len(c) - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i, year=ts.iloc[i].year,
                                     day=ts.iloc[i].normalize(),
                                     fa=(b["regime_trend"].iloc[i] == "falling") and (b["regime_agitation"].iloc[i] == "agitated"),
                                     sf=sf.iloc[i], r1=r.iloc[i],
                                     ex=c[i + h] / c[i] - 1 - drift[(coin, h)],
                                     tot=c[i + h] / c[i] - 1))
    df = pd.DataFrame(rows).dropna(subset=["sf", "ex"])
    out = {}

    def summ(g):
        g = g[g.sf > 0]
        n = len(g)
        if n < 5:
            return pd.Series(dict(n=n))
        sl = stats.linregress(g.sf, g.ex)
        dd = g.groupby("day").ex.sum()
        tm = g.ex.mean() / (dd.std(ddof=1) * np.sqrt(len(dd)) / len(g)) if len(dd) > 1 else np.nan
        return pd.Series(dict(n=n, mean_ex=g.ex.mean(), t_mean=tm, slope=sl.slope, slope_t=sl.slope / sl.stderr if sl.stderr > 0 else np.nan))

    fa = df[df.fa]
    out["FA by horizon"] = fa.groupby("h").apply(summ)
    out["all regimes by horizon"] = df.groupby("h").apply(summ)
    for h in (1, 3):
        g = fa[(fa.h == h) & (fa.sf > 0)].copy()
        g["q"] = pd.qcut(g.sf, 4, labels=False, duplicates="drop")
        out[f"FA h{h} by quartile of scaled fall"] = g.groupby("q").agg(n=("ex", "size"), sf=("sf", "mean"), mean_ex=("ex", "mean"), med_ex=("ex", "median"), win=("ex", lambda x: (x > 0).mean()))
        out[f"FA h{h} by coin"] = g.groupby("coin").apply(summ)
        out[f"FA h{h} by year"] = g.groupby("year").apply(summ)
        a = df[(df.h == h) & (df.sf > 0)].copy()
        a["q"] = pd.cut(a.sf, [0, 0.5, 1, 1.5, 2, 3, 100])
        out[f"all h{h} by scaled fall band"] = a.groupby(["fa", "q"]).agg(n=("ex", "size"), mean_ex=("ex", "mean"), win=("ex", lambda x: (x > 0).mean()))
    # up days in FA, for comparison
    out["FA up/flat days by horizon (mean ex)"] = fa[fa.sf == 0].groupby("h").ex.agg(["size", "mean"])
    return out
