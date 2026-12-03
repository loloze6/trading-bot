def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    drifts = {}
    for coin, wins in data["bars"].items():
        for h in (1, 2, 3, 5, 10):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drifts[(coin, h)] = (np.mean(rs), np.std(rs, ddof=1))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values; op = b["open"].values
            rng = hi - lo
            cl = np.where(rng > 0, (c - lo) / np.where(rng > 0, rng, 1), np.nan)
            inr = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            n = len(b)
            for h in (1, 2, 3, 5, 10):
                for i in range(0, n - h, h):
                    if not inr[i] or np.isnan(cl[i]):
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, cl=cl[i], ex=r - drifts[(coin, h)][0],
                                     sd=drifts[(coin, h)][1], up=c[i] > op[i],
                                     yr=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     rngrel=rng[i] / c[i]))
    df = pd.DataFrame(rows)

    def diff(g):
        q1, q2 = g["cl"].quantile([1/3, 2/3])
        u = g[g.cl >= q2].ex; l = g[g.cl <= q1].ex
        if len(u) < 5 or len(l) < 5:
            return pd.Series(dict(n=len(g), diff=np.nan, t=np.nan))
        t = stats.ttest_ind(u, l, equal_var=False).statistic
        rho = stats.spearmanr(g.cl, g.ex).correlation
        return pd.Series(dict(n=len(g), diff=u.mean() - l.mean(), t=t, spearman=rho,
                              mean_ex=g.ex.mean()))
    out["by_horizon"] = df.groupby("h").apply(diff)
    d2 = df[df.h == 2]
    out["h2_by_coin"] = d2.groupby("coin").apply(diff)
    out["h2_by_year"] = d2.groupby("yr").apply(diff)
    out["h2_by_window"] = d2.groupby("w").apply(diff)
    out["h2_by_updown"] = d2.groupby("up").apply(diff)
    d2 = d2.copy()
    d2["clq"] = pd.qcut(d2.cl, 5, labels=False)
    out["h2_quintiles"] = d2.groupby("clq").agg(n=("ex", "size"), mean_ex=("ex", "mean"),
                                                 cl_mean=("cl", "mean"))
    d2["rq"] = pd.qcut(d2.rngrel, 3, labels=False)
    out["h2_by_range_tercile"] = d2.groupby("rq").apply(diff)
    d1 = df[df.h == 1].copy()
    d1["clq"] = pd.qcut(d1.cl, 5, labels=False)
    out["h1_quintiles"] = d1.groupby("clq").agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    return out
