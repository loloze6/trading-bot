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
            r10 = cl / cl.shift(10) - 1
            dd30 = cl / cl.rolling(30).max() - 1
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, vg=vg.iloc[i], r10=r10.iloc[i], dd30=dd30.iloc[i],
                                     ra=bool(ra.iloc[i]), fwd=c[i + h] / c[i] - 1,
                                     day=pd.Timestamp(b["timestamp"].iloc[i]).normalize(),
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"]); df["ex"] = df["fwd"] - df["drift"]
    d = df[df.ra & df.vg.notna() & df.r10.notna()].copy()
    def summ(g):
        return pd.Series(dict(n=len(g), days=g.day.nunique(), mean_ex=g.ex.mean(), mean_fwd=g.fwd.mean(),
                              share_fall=(g.fwd < 0).mean(),
                              t=stats.ttest_1samp(g.ex, 0).statistic if len(g) > 2 else np.nan))
    def sp(g, x):
        if len(g) < 5: return pd.Series(dict(n=len(g), rho=np.nan, p=np.nan))
        r = stats.spearmanr(g[x], g.ex); return pd.Series(dict(n=len(g), rho=r[0], p=r[1]))
    g = d[d.vg > 0]
    out["grown: rho r10 vs ex by h"] = g.groupby("h").apply(lambda x: sp(x, "r10"))
    out["grown: rho dd30 vs ex by h"] = g.groupby("h").apply(lambda x: sp(x, "dd30"))
    f = d[d.r10 < 0]
    out["r10<0: rho vg vs ex by h"] = f.groupby("h").apply(lambda x: sp(x, "vg"))
    out["all ra: rho r10 vs ex by h"] = d.groupby("h").apply(lambda x: sp(x, "r10"))
    d["score"] = d.vg.clip(lower=0) * (-d.r10).clip(lower=0)
    out["ra: rho score vs ex by h (score>0)"] = d[d.score > 0].groupby("h").apply(lambda x: sp(x, "score"))
    p = d[(d.vg > 0) & (d.r10 < 0)]
    out["pocket grown & r10<0 by h"] = p.groupby("h").apply(summ)
    out["pocket h5 by coin"] = p[p.h == 5].groupby("coin").apply(summ)
    out["pocket h5 by year"] = p[p.h == 5].groupby("year").apply(summ)
    out["rest h5 (not pocket)"] = summ(d[(d.h == 5) & ~((d.vg > 0) & (d.r10 < 0))])
    return out
