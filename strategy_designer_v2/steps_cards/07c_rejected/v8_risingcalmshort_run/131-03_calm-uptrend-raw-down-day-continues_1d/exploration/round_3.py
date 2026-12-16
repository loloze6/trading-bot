def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [2, 3, 5, 7, 10]
    means = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            means[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(c)
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            absmean = pd.Series(np.abs(r1)).shift(1).rolling(60, min_periods=20).mean().values
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            for h in H:
                for off in range(h):
                    for i in range(off, n - h, h):
                        if not rc[i] or np.isnan(r1[i]) or not absmean[i]:
                            continue
                        rows.append(dict(coin=coin, w=w, h=h, off=off, r1=r1[i] * 100, z=r1[i] / absmean[i],
                                         ex=(c[i + h] / c[i] - 1 - means[(coin, h)]) * 100,
                                         year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    # bucket by z across offsets: z<-2, -2..-1, -1..0, 0..1, 1..2, >2
    d["zb"] = pd.cut(d.z, [-99, -2, -1, 0, 1, 2, 99], labels=["<-2", "-2..-1", "-1..0", "0..1", "1..2", ">2"])
    agg = d.groupby(["h", "zb"], observed=True).agg(cases_per_grid=("ex", lambda x: len(x)), ex=("ex", "mean"),
                                                    tex=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
    nh = d.groupby("h").off.nunique()
    agg["cases_per_grid"] = agg["cases_per_grid"] / agg.index.get_level_values(0).map(nh).values
    agg["tex_scaled"] = agg["tex"] / np.sqrt(agg.index.get_level_values(0).map(nh).values)
    out["excess by swing-scaled day, all offsets pooled (tex_scaled ~ one-grid t)"] = agg
    res = []
    for h in H:
        for off in range(h):
            g = d[(d.h == h) & (d.off == off)]
            for part, s in [("all_z", g), ("up_z", g[g.z > 0]), ("down_z", g[g.z < 0])]:
                if len(s) > 15:
                    r = stats.linregress(s.z, s.ex)
                    res.append(dict(h=h, part=part, slope=r.slope, t=r.slope / r.stderr, n=len(s)))
    t = pd.DataFrame(res)
    out["z slope per offset summary"] = t.groupby(["h", "part"]).agg(n=("n", "mean"), slope=("slope", "mean"),
                                                                      t_mean=("t", "mean"), t_min=("t", "min"), t_max=("t", "max"))
    g = d[(d.h == 3) & (d.off == 0)]
    res = []
    for k, s in g.groupby("coin"):
        if len(s) > 15:
            r = stats.linregress(s.z, s.ex); res.append(dict(k=k, n=len(s), slope=r.slope, t=r.slope / r.stderr))
    for k, s in g.groupby("year"):
        if len(s) > 15:
            r = stats.linregress(s.z, s.ex); res.append(dict(k=str(k), n=len(s), slope=r.slope, t=r.slope / r.stderr))
    out["h3 off0 z slope by coin/year"] = pd.DataFrame(res)
    return out
