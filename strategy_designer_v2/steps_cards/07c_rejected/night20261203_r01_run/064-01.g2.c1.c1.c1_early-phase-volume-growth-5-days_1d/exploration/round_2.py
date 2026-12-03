def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    for coin, wins in bars.items():
        allr = {h: [] for h in H}
        tmp = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; n = len(df)
            v = df["volume"].astype(float)
            lvr_win = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean()).values
            raw = df.get("debug_info.components.vol_growth.last_history_value")
            post = df.get("debug_info.components.vol_growth.post_pipeline_value")
            ra = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")).values
            age = np.zeros(n); a = 0
            for i in range(n):
                a = a + 1 if ra[i] else 0; age[i] = a
            rv = pd.Series(c).pct_change().rolling(20).std().values
            for h in H:
                for i in range(0, n - h, h):
                    r = c[i + h] / c[i] - 1
                    allr[h].append(r)
                    tmp.append(dict(coin=coin, w=w, h=h, r=r, ra=ra[i], age=age[i],
                                    slot=df["regime"].iloc[i],
                                    raw=raw.iloc[i] if raw is not None else np.nan,
                                    post=post.iloc[i] if post is not None else np.nan,
                                    lvrw=lvr_win[i], fc=df["forecast"].iloc[i], rv=rv[i],
                                    day=str(pd.Timestamp(df["timestamp"].iloc[i]).date()),
                                    year=pd.Timestamp(df["timestamp"].iloc[i]).year))
        dr = {h: np.mean(allr[h]) for h in H}
        for t in tmp:
            t["ex"] = t["r"] - dr[t["h"]]
        rows += tmp
    R = pd.DataFrame(rows)
    R["lv"] = R["raw"].fillna(R["lvrw"])
    out = {}
    def reg(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 10: return pd.Series(dict(n=len(d)))
        # day-clustered-ish: aggregate by day
        g = d.groupby("day").agg(x=(x, "mean"), ex=("ex", "mean"))
        s = stats.linregress(d[x], d["ex"]); sg = stats.linregress(g["x"], g["ex"])
        q = d[x] > d[x].median()
        return pd.Series(dict(n=len(d), days=len(g), slope=s.slope, t=s.slope / s.stderr,
                              t_dayagg=sg.slope / sg.stderr,
                              ex_top_half=d.loc[q, "ex"].mean(), ex_bot_half=d.loc[~q, "ex"].mean(),
                              short_top_half=-d.loc[q, "ex"].mean()))
    T = R[(R.slot == "trending") & R.ra]
    out["trending slot & RA: on raw lvr (recorded)"] = T.groupby("h").apply(lambda d: reg(d, "raw"))
    out["trending slot & RA: on post-pipeline forecast input"] = T.groupby("h").apply(lambda d: reg(d, "post"))
    RA = R[R.ra]
    out["all RA: on lv (recorded raw else window lvr)"] = RA.groupby("h").apply(lambda d: reg(d, "lv"))
    RA = RA.assign(ageb=pd.cut(RA.age, [0, 20, 42, 62, 120, 1000]))
    out["RA h5 by run-age bucket, slope on lv"] = RA[RA.h == 5].groupby("ageb").apply(lambda d: reg(d, "lv"))
    out["RA h3 by run-age bucket, slope on lv"] = RA[RA.h == 3].groupby("ageb").apply(lambda d: reg(d, "lv"))
    E = RA[RA.age <= 62]
    out["RA age<=62 h5 by coin"] = E[E.h == 5].groupby("coin").apply(lambda d: reg(d, "lv"))
    out["RA age<=62 h5 by year"] = E[E.h == 5].groupby("year").apply(lambda d: reg(d, "lv"))
    # short side only: lv>0 grading, short excess = -ex
    for h in [3, 5, 10]:
        d = E[(E.h == h)].dropna(subset=["lv"])
        d = d.assign(q=pd.qcut(d["lv"], 4, labels=False))
        out[f"RA age<=62 h{h} by lv quartile (short excess=-ex)"] = d.groupby("q").agg(
            n=("ex", "size"), lv=("lv", "mean"), short_ex=("ex", lambda x: -x.mean()),
            t=("ex", lambda x: -stats.ttest_1samp(x, 0).statistic))
    # interaction with recent volatility in early RA
    d = E[E.h == 5].dropna(subset=["lv", "rv"])
    d = d.assign(hv=d.rv > d.rv.median())
    out["RA age<=62 h5 by 20d vol half"] = d.groupby("hv").apply(lambda x: reg(x, "lv"))
    out["coverage"] = pd.Series(dict(RA_bars_trending=int((R[R.h == 1].ra & (R[R.h == 1].slot == "trending")).sum()),
                                      RA_bars=int(R[R.h == 1].ra.sum()),
                                      raw_present_in_RA=float(R[(R.h == 1) & R.ra]["raw"].notna().mean())))
    return out
