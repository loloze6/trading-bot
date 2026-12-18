def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    def slope_t(x, y):
        m = x.notna() & y.notna()
        if m.sum() < 5: return (np.nan, np.nan, int(m.sum()))
        res = stats.linregress(x[m], y[m])
        return (res.slope, res.slope / res.stderr if res.stderr > 0 else np.nan, int(m.sum()))
    def cases(h, lb):
        rows = []
        for coin, ws in bars.items():
            for w, df in ws.items():
                df = df.reset_index(drop=True)
                c = df["close"].values; y = df["us_2y_yield"].values
                n = len(df)
                for i in range(0, n - h, h):
                    dy = -(y[i] - y[i - lb]) if i >= lb else np.nan  # fall positive
                    rows.append(dict(coin=coin, w=w, ts=df["timestamp"].iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     f=df["forecast"].iloc[i], dy=dy,
                                     trend=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i],
                                     r=c[i + h] / c[i] - 1))
        g = pd.DataFrame(rows)
        g["ex"] = g["r"] - g.groupby("coin")["r"].transform("mean")
        return g
    # 1) raw yield fall over lookback lb predicting next h days, date-level
    tab = {}
    for lb in [5, 10, 20, 40]:
        for h in [1, 3, 5, 10, 20]:
            g = cases(h, lb)
            d = g.groupby("ts").agg(dy=("dy", "mean"), ex=("ex", "mean"))
            s, t, n = slope_t(d["dy"], d["ex"])
            tab[f"lb{lb}_h{h}"] = dict(slope=s, t=t, dates=n)
    out["raw yield fall (pp) -> next h excess, date-level"] = pd.DataFrame(tab).T
    # 2) forecast at h3 and h5: by year, by trend, by agitation, by side
    for h in [3, 5]:
        g = cases(h, 20)
        for col in ["year", "trend", "ag"]:
            rows = {}
            for k, sub in g.groupby(col):
                d = sub.groupby("ts").agg(f=("f", "mean"), ex=("ex", "mean"))
                s, t, n = slope_t(d["f"], d["ex"])
                rows[k] = dict(slope=s, t=t, dates=n)
            out[f"h{h} forecast slope by {col}"] = pd.DataFrame(rows).T
        d = g.groupby("ts").agg(f=("f", "mean"), ex=("ex", "mean"))
        rows = {}
        for nm, sub in [("long side f>0", d[d.f > 0]), ("short side f<0", d[d.f < 0])]:
            s, t, n = slope_t(sub["f"], sub["ex"])
            rows[nm] = dict(slope=s, t=t, dates=n, mean_ex=sub["ex"].mean(),
                            t_mean=sub["ex"].mean() / (sub["ex"].std() / np.sqrt(len(sub))))
        out[f"h{h} by side (date-level)"] = pd.DataFrame(rows).T
        d["fq"] = pd.qcut(d["f"], 5, labels=False, duplicates="drop")
        out[f"h{h} date-level forecast quintile"] = d.groupby("fq").agg(f=("f", "mean"), ex=("ex", "mean"), n=("ex", "size"))
    # 3) same-day and lagged daily: coin daily return vs daily yield change (fall positive)
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            r = df["close"].pct_change()
            dy = -df["us_2y_yield"].diff()
            for lag in range(0, 6):
                rows.append(pd.DataFrame(dict(lag=lag, ts=df["timestamp"], r=r, dy=dy.shift(lag))))
    a = pd.concat(rows)
    lagt = {}
    for lag, sub in a.groupby("lag"):
        d = sub.groupby("ts").agg(r=("r", "mean"), dy=("dy", "mean"))
        d = d[d.dy != 0]
        s, t, n = slope_t(d["dy"], d["r"])
        lagt[lag] = dict(slope=s, t=t, days=n)
    out["daily coin return on yield fall lagged k days"] = pd.DataFrame(lagt).T
    return out
