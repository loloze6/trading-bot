def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    h = 7
    drift, usual = {}, {}
    for coin, ws in bars.items():
        rets = []
        for w, df in ws.items():
            c = df["close"].values
            for i in range(0, len(c) - h, h):
                rets.append(c[i + h] / c[i] - 1)
        drift[coin] = np.mean(rets); usual[coin] = np.std(rets, ddof=1)

    def summ(g):
        x = g["ex_short"]
        if len(x) < 2:
            return pd.Series(dict(n=len(x), days=len(x), mean_ex_short=x.mean() if len(x) else np.nan, t=np.nan))
        daysum = g.groupby("day")["ex_short"].apply(lambda s: (s - x.mean()).sum())
        G = len(daysum)
        se = np.sqrt((daysum ** 2).sum() * G / max(G - 1, 1)) / len(x)
        return pd.Series(dict(n=len(x), days=G, mean_ex_short=x.mean(), t=x.mean() / se if se > 0 else np.nan))

    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = pd.Series(df["close"].values)
            n = len(c)
            rr = {L: c.pct_change(L).values for L in [7, 14, 30, 60]}
            tr = df["regime_trend"].values; ag = df["regime_agitation"].values
            ts = pd.to_datetime(df["timestamp"])
            for off in range(7):
                for i in range(off, n - h, h):
                    if tr[i] != "choppy" or ag[i] != "agitated":
                        continue
                    fwd = c[i + h] / c[i] - 1
                    d = dict(coin=coin, win=w, off=off, day=ts[i].normalize(),
                             ex_short=-(fwd - drift[coin]), month=ts[i].month)
                    for L in rr:
                        d[f"r{L}"] = rr[L][i]
                    rows.append(d)
    d = pd.DataFrame(rows)
    base = d[(d.r30 < 0)]
    out["month down, by grid offset (the plan's grid = 0)"] = base.groupby("off").apply(summ)
    out["month up, by grid offset"] = d[d.r30 > 0].groupby("off").apply(summ)
    g0 = d[d.off == 0]
    res = []
    for L in [7, 14, 30, 60]:
        s = g0[g0[f"r{L}"] < 0].dropna(subset=[f"r{L}"])
        r = summ(s); r["lookback"] = L
        r["spearman |rL| vs ex_short"] = stats.spearmanr(s[f"r{L}"].abs(), s["ex_short"]).correlation if len(s) > 3 else np.nan
        res.append(r)
    out["offset 0, down over lookback L"] = pd.DataFrame(res).set_index("lookback")
    s = base.dropna(subset=["r7"]).copy()
    s["last week"] = np.where(s.r7 < 0, "week down too", "week bounced")
    out["month down, all offsets, by last week"] = s.groupby("last week").apply(summ)
    s["q"] = pd.qcut(s.r30.abs(), 4, labels=["q1 shallow", "q2", "q3", "q4 deep"])
    out["month down, all offsets, by |r30| quartile"] = s.groupby("q").apply(summ)
    out["month down, all offsets, by coin"] = base.groupby("coin").apply(summ)
    return out
