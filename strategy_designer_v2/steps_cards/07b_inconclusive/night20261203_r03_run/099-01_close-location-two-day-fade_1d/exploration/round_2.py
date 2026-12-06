def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        dr = {}
        for h in (2, 3):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            dr[h] = (np.mean(rs), np.std(rs, ddof=1))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values
            rng = hi - lo
            cl = np.where(rng > 0, (c - lo) / np.where(rng > 0, rng, 1), np.nan)
            inr = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for h in (2, 3):
                for off in range(h):
                    for i in range(off, n - h, h):
                        if not inr[i] or np.isnan(cl[i]):
                            continue
                        r = c[i + h] / c[i] - 1
                        rows.append(dict(coin=coin, w=w, h=h, off=off, cl=cl[i],
                                         ex=r - dr[h][0], tot=r, drift=dr[h][0],
                                         day=ts.iloc[i].normalize(), yr=ts.iloc[i].year))
    df = pd.DataFrame(rows)

    def diff(g):
        q1, q2 = g["cl"].quantile([1/3, 2/3])
        u = g[g.cl >= q2]; l = g[g.cl <= q1]
        if len(u) < 5 or len(l) < 5:
            return pd.Series(dict(n=len(g)))
        t = stats.ttest_ind(u.ex, l.ex, equal_var=False).statistic
        # upper third alone, day-clustered
        ud = u.groupby("day").ex.sum()
        tu = u.ex.mean() / (ud.std(ddof=1) * np.sqrt(len(ud)) / len(u))
        return pd.Series(dict(n=len(g), diff=u.ex.mean() - l.ex.mean(), t=t,
                              upper_ex=u.ex.mean(), upper_t_day=tu, upper_tot=u.tot.mean(),
                              lower_ex=l.ex.mean(), mean_drift=g.drift.mean()))
    out["by_h_offset"] = df.groupby(["h", "off"]).apply(diff)
    d2 = df[(df.h == 2) & (df.off == 0)].copy()
    # graded within upper half
    d2["clb"] = pd.cut(d2.cl, [0, 0.2, 0.4, 0.6, 0.8, 0.9, 1.0001], include_lowest=True)
    out["h2_bins"] = d2.groupby("clb").agg(n=("ex", "size"), mean_ex=("ex", "mean"),
                                            mean_tot=("tot", "mean"))
    out["h2_coin_year_upper"] = d2.groupby("coin").apply(diff)[["n", "upper_ex", "upper_tot", "diff", "t"]]
    out["h2_regime_share_by_coin"] = pd.Series({c: np.mean([((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).mean() for b in w.values()]) for c, w in data["bars"].items()})
    return out
