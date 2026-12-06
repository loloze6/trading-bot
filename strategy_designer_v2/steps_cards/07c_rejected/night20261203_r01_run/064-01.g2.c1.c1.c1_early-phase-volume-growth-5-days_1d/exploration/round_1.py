def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        allret = {h: [] for h in H}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            v = df["volume"].astype(float)
            m1 = v.rolling(30).mean()
            m0 = v.shift(30).rolling(30).mean()
            lvr = np.log(m1 / m0)
            ra = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")).values
            # age of the rising agitated run inside window
            age = np.zeros(len(df)); a = 0
            for i in range(len(df)):
                a = a + 1 if ra[i] else 0
                age[i] = a
            ret30 = pd.Series(c).pct_change(30).values
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    r = c[i + h] / c[i] - 1
                    allret[h].append(r)
                    rows.append(dict(coin=coin, w=w, h=h, i=i, r=r, lvr=lvr.iloc[i], ra=ra[i],
                                     age=age[i], fc=df["forecast"].iloc[i], ret30=ret30[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
        for h in H:
            drift[(coin, h)] = np.mean(allret[h]) if allret[h] else np.nan
    R = pd.DataFrame(rows)
    R["ex"] = R["r"] - [drift[(c, h)] for c, h in zip(R["coin"], R["h"])]
    R["short_ex"] = -R["ex"]
    out = {}
    def reg(d):
        d = d.dropna(subset=["lvr", "ex"])
        if len(d) < 8: return pd.Series(dict(n=len(d)))
        s = stats.linregress(d["lvr"], d["ex"])
        hi = d[d.lvr > 0]["ex"]; lo = d[d.lvr <= 0]["ex"]
        t2 = stats.ttest_ind(hi, lo, equal_var=False).statistic if len(hi) > 2 and len(lo) > 2 else np.nan
        return pd.Series(dict(n=len(d), slope=s.slope, t_slope=s.slope / s.stderr,
                              ex_grew=hi.mean(), ex_shrank=lo.mean(), t_grew_minus_shrank=t2,
                              mean_ex=d["ex"].mean(), t_mean=stats.ttest_1samp(d["ex"], 0).statistic))
    RA = R[R.ra]
    out["RA by horizon (slope of excess on log vol ratio)"] = RA.groupby("h").apply(reg)
    out["not RA by horizon"] = R[~R.ra].groupby("h").apply(reg)
    out["RA early(age<=62) by h"] = RA[RA.age <= 62].groupby("h").apply(reg)
    out["RA late(age>62) by h"] = RA[RA.age > 62].groupby("h").apply(reg)
    r5 = RA[RA.h == 5]
    out["RA h5 by coin"] = r5.groupby("coin").apply(reg)
    out["RA h5 by year"] = r5.groupby("year").apply(reg)
    r10 = RA[RA.h == 10]
    out["RA h10 by coin"] = r10.groupby("coin").apply(reg)
    out["RA h10 by year"] = r10.groupby("year").apply(reg)
    # quintiles of 30d return within RA, h5 and h10
    for h in [5, 10]:
        d = RA[RA.h == h].dropna(subset=["ret30"])
        d = d.assign(q=pd.qcut(d["ret30"], 4, labels=False))
        out[f"RA h{h} by 30d-return quartile: mean excess"] = d.groupby("q").agg(
            n=("ex", "size"), ret30=("ret30", "mean"), mean_ex=("ex", "mean"),
            t=("ex", lambda x: stats.ttest_1samp(x, 0).statistic))
        d2 = d.dropna(subset=["lvr"])
        out[f"RA h{h} slope on 30d return"] = pd.Series(dict(n=len(d), **{k: v for k, v in zip(
            ["slope", "t"], [stats.linregress(d["ret30"], d["ex"]).slope,
                             stats.linregress(d["ret30"], d["ex"]).slope / stats.linregress(d["ret30"], d["ex"]).stderr])}))
    # volume ratio quartiles h5/h10
    for h in [5, 10, 20]:
        d = RA[RA.h == h].dropna(subset=["lvr"])
        d = d.assign(q=pd.qcut(d["lvr"], 4, labels=False))
        out[f"RA h{h} by log-vol-ratio quartile"] = d.groupby("q").agg(
            n=("ex", "size"), lvr=("lvr", "mean"), mean_ex=("ex", "mean"),
            t=("ex", lambda x: stats.ttest_1samp(x, 0).statistic))
    out["share RA bars with lvr NaN (h1)"] = float(R[(R.h == 1) & R.ra]["lvr"].isna().mean())
    return out
