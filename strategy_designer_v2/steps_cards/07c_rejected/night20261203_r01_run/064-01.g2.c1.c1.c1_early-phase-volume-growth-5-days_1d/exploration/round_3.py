def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10]
    rows = []
    for coin, wins in bars.items():
        tmp = []; allr = {h: [] for h in H}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float); n = len(df)
            v = df["volume"].astype(float)
            hi = df["high"].astype(float); lo = df["low"].astype(float)
            raw = df.get("debug_info.components.vol_growth.last_history_value")
            lvw = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            lv = (raw.fillna(lvw) if raw is not None else lvw).values
            vs = np.log(v.rolling(5).mean() / v.rolling(30).mean()).values
            r5 = c.pct_change(5).values; r10 = c.pct_change(10).values; r30 = c.pct_change(30).values
            rng = np.log(((hi - lo) / c).rolling(5).mean() / ((hi - lo) / c).rolling(30).mean()).values
            ra = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")).values
            cv = c.values
            for h in H:
                for i in range(0, n - h, h):
                    r = cv[i + h] / cv[i] - 1
                    allr[h].append(r)
                    tmp.append(dict(coin=coin, h=h, r=r, ra=ra[i], lv=lv[i], vs=vs[i], r5=r5[i], r10=r10[i],
                                    r30=r30[i], rng=rng[i],
                                    day=str(pd.Timestamp(df["timestamp"].iloc[i]).date()),
                                    year=pd.Timestamp(df["timestamp"].iloc[i]).year))
        dr = {h: np.mean(allr[h]) for h in H}
        for t in tmp: t["sx"] = -(t["r"] - dr[t["h"]])
        rows += tmp
    R = pd.DataFrame(rows)
    RA = R[R.ra]
    out = {}
    def reg(d, x):
        d = d.dropna(subset=[x, "sx"])
        if len(d) < 10: return pd.Series(dict(n=len(d)))
        g = d.groupby("day").agg(x=(x, "mean"), sx=("sx", "mean"))
        sg = stats.linregress(g["x"], g["sx"])
        return pd.Series(dict(n=len(d), days=len(g), slope=sg.slope, t_dayagg=sg.slope / sg.stderr,
                              mean_short_ex=d.sx.mean()))
    for x in ["r5", "r10", "r30", "vs", "rng", "lv"]:
        out[f"RA short excess slope on {x}"] = RA.groupby("h").apply(lambda d: reg(d, x))
    for x in ["r10", "vs", "rng"]:
        for h in H:
            d = RA[RA.h == h].dropna(subset=[x])
            d = d.assign(q=pd.qcut(d[x], 4, labels=False))
            out[f"RA h{h} short excess by {x} quartile"] = d.groupby("q").agg(
                n=("sx", "size"), x=(x, "mean"), short_ex=("sx", "mean"),
                t=("sx", lambda s: stats.ttest_1samp(s, 0).statistic))
    d = RA[RA.h == 5]
    out["RA h5 slope on vs by coin"] = d.groupby("coin").apply(lambda z: reg(z, "vs"))
    out["RA h5 slope on vs by year"] = d.groupby("year").apply(lambda z: reg(z, "vs"))
    out["RA h5 slope on r10 by coin"] = d.groupby("coin").apply(lambda z: reg(z, "r10"))
    return out
