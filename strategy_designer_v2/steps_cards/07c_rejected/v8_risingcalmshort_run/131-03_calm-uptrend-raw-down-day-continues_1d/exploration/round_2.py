def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [2, 3, 5, 7]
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
                        if not rc[i] or np.isnan(r1[i]):
                            continue
                        rows.append(dict(coin=coin, w=w, h=h, off=off, r1=r1[i] * 100,
                                         z=r1[i] / absmean[i] if absmean[i] else np.nan,
                                         ex=(c[i + h] / c[i] - 1 - means[(coin, h)]) * 100,
                                         year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    res = []
    for h in H:
        for off in range(h):
            g = d[(d.h == h) & (d.off == off)]
            for part, s in [("all", g), ("up", g[g.r1 > 0]), ("down", g[g.r1 < 0])]:
                if len(s) > 15:
                    r = stats.linregress(s.r1, s.ex)
                    res.append(dict(h=h, off=off, part=part, n=len(s), slope=r.slope, t=r.slope / r.stderr, mean_ex=s.ex.mean()))
    t = pd.DataFrame(res)
    out["slope t per grid offset (summary)"] = t.groupby(["h", "part"]).agg(n=("n", "mean"), slope=("slope", "mean"),
                                                                          t_mean=("t", "mean"), t_min=("t", "min"), t_max=("t", "max"),
                                                                          mean_ex=("mean_ex", "mean"))
    g3 = d[(d.h == 3) & (d.off == 0)].copy()
    g3["upq"] = np.where(g3.r1 > 0, pd.qcut(g3.r1.where(g3.r1 > 0), 3, labels=False), -1)
    out["h3 off0 up-day terciles (-1 = down days)"] = g3.groupby("upq").agg(n=("ex", "size"), r1=("r1", "mean"), ex=("ex", "mean"),
                                                                          tex=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
    res = []
    for (k), s in g3[g3.r1 > 0].groupby("coin"):
        if len(s) > 10:
            r = stats.linregress(s.r1, s.ex); res.append(dict(k=k, n=len(s), slope=r.slope, t=r.slope / r.stderr))
    for (k), s in g3[g3.r1 > 0].groupby("year"):
        if len(s) > 10:
            r = stats.linregress(s.r1, s.ex); res.append(dict(k=str(k), n=len(s), slope=r.slope, t=r.slope / r.stderr))
    out["h3 up days slope by coin and year"] = pd.DataFrame(res)
    s = g3.dropna(subset=["z"])
    r = stats.linregress(s.z, s.ex)
    out["h3 all: slope on z (swing-scaled)"] = f"n={len(s)} slope={r.slope:.3f} t={r.slope/r.stderr:.2f}"
    g7 = d[(d.h == 7) & (d.off == 0)].copy()
    g7["dq"] = np.where(g7.r1 < 0, pd.qcut(g7.r1.where(g7.r1 < 0), 3, labels=False), -1)
    out["h7 off0 down-day terciles (-1 = up days)"] = g7.groupby("dq").agg(n=("ex", "size"), r1=("r1", "mean"), ex=("ex", "mean"),
                                                                          tex=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
    return out
