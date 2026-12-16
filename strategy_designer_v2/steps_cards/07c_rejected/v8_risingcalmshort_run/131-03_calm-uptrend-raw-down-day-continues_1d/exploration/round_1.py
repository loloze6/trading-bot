def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [1, 3, 7, 14]
    rows = []
    # coin mean h-bar return over all windows (non-overlapping grid)
    means = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            means[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            # 5-day prior return, 20-day prior return
            r5 = np.full(n, np.nan); r5[5:] = c[5:] / c[:-5] - 1
            absmean = pd.Series(np.abs(r1)).shift(1).rolling(60, min_periods=20).mean().values
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            for h in H:
                for i in range(0, n - h, h):
                    if not rc[i] or np.isnan(r1[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, r1=r1[i], r5=r5[i], z=r1[i] / absmean[i] if absmean[i] else np.nan,
                                     fwd=c[i + h] / c[i] - 1, ex=c[i + h] / c[i] - 1 - means[(coin, h)],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year, ts=b["timestamp"].iloc[i]))
    d = pd.DataFrame(rows)
    # slopes by horizon on raw r1 (all days), and on down days only, up days only
    sl = []
    for h in H:
        g = d[d.h == h]
        for name, s in [("all", g), ("down", g[g.r1 < 0]), ("up", g[g.r1 > 0])]:
            if len(s) > 10:
                r = stats.linregress(s.r1 * 100, s.ex * 100)
                sl.append(dict(h=h, part=name, n=len(s), slope=r.slope, t=r.slope / r.stderr, mean_ex=s.ex.mean() * 100))
        s = g.dropna(subset=["r5"])
        r = stats.linregress(s.r5 * 100, s.ex * 100)
        sl.append(dict(h=h, part="r5_all", n=len(s), slope=r.slope, t=r.slope / r.stderr, mean_ex=s.ex.mean() * 100))
    out["slopes excess% on day% (and 5d%)"] = pd.DataFrame(sl)
    g7 = d[d.h == 7].copy()
    g7["q"] = pd.qcut(g7.r1, 5, labels=False)
    out["h7 by day-return quintile"] = g7.groupby("q").agg(n=("ex", "size"), r1=("r1", lambda x: x.mean() * 100),
                                                          ex=("ex", lambda x: x.mean() * 100), fwd=("fwd", lambda x: x.mean() * 100),
                                                          tex=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
    g3 = d[d.h == 3].copy()
    g3["q"] = pd.qcut(g3.r1, 5, labels=False)
    out["h3 by day-return quintile"] = g3.groupby("q").agg(n=("ex", "size"), r1=("r1", lambda x: x.mean() * 100),
                                                          ex=("ex", lambda x: x.mean() * 100),
                                                          tex=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
    g7["q5"] = pd.qcut(g7.r5, 5, labels=False)
    out["h7 by 5d-return quintile"] = g7.groupby("q5").agg(n=("ex", "size"), r5=("r5", lambda x: x.mean() * 100),
                                                          ex=("ex", lambda x: x.mean() * 100),
                                                          tex=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
    def sl_by(gp):
        res = []
        for k, s in g7.groupby(gp):
            if len(s) > 15:
                r = stats.linregress(s.r1 * 100, s.ex * 100)
                res.append(dict(k=k, n=len(s), slope=r.slope, t=r.slope / r.stderr, mean_ex=s.ex.mean() * 100))
        return pd.DataFrame(res)
    out["h7 slope by coin"] = sl_by("coin")
    out["h7 slope by year"] = sl_by("year")
    # the book: by coin mean daily book return in regime
    return out
