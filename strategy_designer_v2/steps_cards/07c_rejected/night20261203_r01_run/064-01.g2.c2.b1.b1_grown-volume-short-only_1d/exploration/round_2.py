def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            cl = b["close"].astype(float); c = cl.values; v = b["volume"].astype(float)
            m30 = v.rolling(30).mean(); vg = np.log(m30 / m30.shift(30))
            r30 = cl / cl.shift(30) - 1
            r10 = cl / cl.shift(10) - 1
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, vg=vg.iloc[i], r30=r30.iloc[i], r10=r10.iloc[i],
                                     ra=bool(ra.iloc[i]), fwd=c[i + h] / c[i] - 1,
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"]); df["ex"] = df["fwd"] - df["drift"]
    d = df[df.ra & df.vg.notna() & df.r30.notna()].copy()
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex=g.ex.mean(), mean_fwd=g.fwd.mean(), share_fall=(g.fwd < 0).mean(),
                              t=stats.ttest_1samp(g.ex, 0).statistic if len(g) > 2 else np.nan))
    d["vg_pos"] = d.vg > 0
    d["r30_hi"] = d.groupby("h").r30.transform(lambda s: s > s.median())
    out["ra grown/shrunk x r30 half by h"] = d.groupby(["h", "vg_pos", "r30_hi"]).apply(summ)
    d["r10_hi"] = d.groupby("h").r10.transform(lambda s: s > s.median())
    out["ra grown/shrunk x r10 half by h"] = d.groupby(["h", "vg_pos", "r10_hi"]).apply(summ)
    d5 = d[d.h == 5]
    out["ra h5 by coin, vg_pos"] = d5.groupby(["coin", "vg_pos"]).apply(summ)
    out["ra h5 by year, vg_pos"] = d5.groupby(["year", "vg_pos"]).apply(summ)
    out["ra all cases by h"] = d.groupby("h").apply(summ)
    return out
