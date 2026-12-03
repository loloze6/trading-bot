def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            c = b["close"].values
            v = b["volume"].astype(float)
            tr = b["regime_trend"].values; ag = b["regime_agitation"].values
            ra = (tr == "rising") & (ag == "agitated")
            age = np.zeros(n); a = 0
            tage = np.zeros(n); ta = 0
            aage = np.zeros(n); aa = 0
            for i in range(n):
                a = a + 1 if ra[i] else 0; age[i] = a
                ta = ta + 1 if tr[i] == "rising" else 0; tage[i] = ta
                aa = aa + 1 if ag[i] == "agitated" else 0; aage[i] = aa
            vg30 = np.log(v.rolling(30).sum() / v.shift(30).rolling(30).sum())
            vz = (vg30 - vg30.rolling(60, min_periods=20).mean()) / vg30.rolling(60, min_periods=20).std()
            r30 = pd.Series(c).pct_change(30)
            fc = b["forecast"].values
            for h in [5, 10]:
                for i in range(0, n - h, h):
                    day = pd.Timestamp(b["timestamp"].iat[i]).floor("D")
                    rows.append(dict(coin=coin, w=w, h=h, ra=ra[i], age=age[i], tage=tage[i], aage=aage[i],
                                     vg30=vg30.iat[i], vz=vz.iat[i], r30=r30.iat[i], fc=fc[i], day=day,
                                     ret=c[i + h] / c[i] - 1, year=day.year))
    df = pd.DataFrame(rows)
    df["ex"] = df["ret"] - df.groupby(["coin", "h"])["ret"].transform("mean")
    out = {}
    RA = df[df.ra].dropna(subset=["vg30"])
    def daytt(x, d):
        s = pd.Series(x.values, index=d.values).groupby(level=0).sum()
        return s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if len(s) > 2 else np.nan, len(s)
    res = []
    for h in [5, 10]:
        g = RA[RA.h == h]
        for name, sub in [("grown vg30>0", g[g.vg30 > 0]), ("shrunk", g[g.vg30 <= 0]),
                          ("grown & z>0", g[(g.vg30 > 0) & (g.vz > 0)]), ("z>0", g[g.vz > 0]), ("z<=0", g[g.vz <= 0]),
                          ("fc<0 (test short)", g[g.fc < 0]), ("fc>0 (test long)", g[g.fc > 0]),
                          ("grown, age<=41", g[(g.vg30 > 0) & (g.age <= 41)]), ("grown, age>41", g[(g.vg30 > 0) & (g.age > 41)])]:
            if len(sub) > 2:
                t, nd = daytt(-sub.ex, sub.day)
                res.append(dict(h=h, grp=name, n=len(sub), days=nd, ex=sub.ex.mean(), short_gain=-sub.ex.mean(), t_short=t, ret=sub.ret.mean()))
    out["short side groups"] = pd.DataFrame(res)
    g = RA[RA.h == 5]
    out["h5 rho vz vs ex, by fresh"] = pd.DataFrame([dict(grp=k, n=len(s), rho=stats.spearmanr(s.vz, s.ex, nan_policy="omit")[0]) for k, s in
        [("all", g), ("age<=41", g[g.age <= 41]), ("age>41", g[g.age > 41]), ("tage<=41", g[g.tage <= 41]), ("aage<=41", g[g.aage <= 41]),
         ("test active fc!=0", g[g.fc != 0])] if len(s) > 5])
    gg = g[g.vg30 > 0].copy()
    gg["vq"] = pd.qcut(gg.vg30, 3, labels=False)
    out["h5 grown terciles"] = gg.groupby("vq").agg(n=("ex", "size"), vg=("vg30", "mean"), ex=("ex", "mean"), agemed=("age", "median"))
    gg["rq"] = pd.qcut(gg.r30, 2, labels=False)
    out["h5 grown by 30d return half"] = gg.groupby("rq").agg(n=("ex", "size"), r30=("r30", "mean"), ex=("ex", "mean"))
    out["h5 grown by coin"] = gg.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"))
    out["h5 grown by year"] = gg.groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"))
    return out
