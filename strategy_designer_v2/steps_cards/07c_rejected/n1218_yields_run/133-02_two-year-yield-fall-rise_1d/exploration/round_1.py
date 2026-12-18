def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    def grid_cases(h):
        rows = []
        for coin, ws in bars.items():
            for w, df in ws.items():
                df = df.reset_index(drop=True)
                c = df["close"].values
                n = len(df)
                for i in range(0, n - h, h):
                    past = c[i] / c[i - 20] - 1 if i >= 20 else np.nan
                    rows.append(dict(coin=coin, w=w, ts=df["timestamp"].iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     f=df["forecast"].iloc[i], y2=df["us_2y_yield"].iloc[i],
                                     trend=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i],
                                     r=c[i + h] / c[i] - 1, past=past))
        g = pd.DataFrame(rows)
        g["ex"] = g["r"] - g.groupby("coin")["r"].transform("mean")
        return g
    def slope_t(x, y):
        m = x.notna() & y.notna()
        if m.sum() < 5: return (np.nan, np.nan, int(m.sum()))
        res = stats.linregress(x[m], y[m])
        return (res.slope, res.slope / res.stderr if res.stderr > 0 else np.nan, int(m.sum()))
    hz = {}
    for h in [3, 5, 10, 20, 40, 60]:
        g = grid_cases(h)
        d = g.groupby("ts").agg(f=("f", "mean"), ex=("ex", "mean"))
        s, t, n = slope_t(d["f"], d["ex"])
        # by side, case-level mean signed excess
        long_ = g[g.f > 0]["ex"]; short_ = g[g.f < 0]["ex"]
        hz[h] = dict(slope=s, t=t, dates=n,
                     long_mean_ex=long_.mean(), long_n=len(long_),
                     short_mean_ex=short_.mean(), short_n=len(short_),
                     diff_t=stats.ttest_ind(long_, short_, equal_var=False).statistic)
    out["by horizon (date-level slope; long=yield fell)"] = pd.DataFrame(hz).T
    g = grid_cases(20)
    g["fq"] = pd.qcut(g["f"], 5, labels=False, duplicates="drop")
    out["h20 by forecast quintile"] = g.groupby("fq").agg(f=("f", "mean"), ex=("ex", "mean"), n=("ex", "size"))
    def grp(col):
        rows = {}
        for k, sub in g.groupby(col):
            d = sub.groupby("ts").agg(f=("f", "mean"), ex=("ex", "mean"))
            s, t, n = slope_t(d["f"], d["ex"])
            rows[k] = dict(slope=s, t=t, dates=n, cases=len(sub))
        return pd.DataFrame(rows).T
    out["h20 by trend"] = grp("trend")
    out["h20 by agitation"] = grp("ag")
    out["h20 by year"] = grp("year")
    out["h20 by coin"] = grp("coin")
    # priced in before? past 20d coin return vs forecast
    d = g.groupby("ts").agg(f=("f", "mean"), past=("past", "mean"))
    s, t, n = slope_t(d["f"], d["past"])
    out["past 20d coin return on forecast (same-time)"] = pd.Series(dict(slope=s, t=t, dates=n))
    # yield level change (raw) next 20d vs coin
    return out
