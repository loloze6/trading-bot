def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 2, 3, 5, 10, 20]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; lo = b["low"].values; hi = b["high"].values
            n = len(b)
            low20 = pd.Series(lo).shift(1).rolling(20).min().values
            hi20 = pd.Series(hi).shift(1).rolling(20).max().values
            rr = pd.Series((hi - lo) / c)
            q20 = rr.rolling(20).mean().values
            q120 = rr.rolling(120, min_periods=60).mean().values
            ret1 = pd.Series(c).pct_change().values
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            brk = (c < low20) & rc
            # previous break within 20 bars (first break vs repeated)
            prevb = pd.Series(brk.astype(float)).shift(1).rolling(20, min_periods=1).max().fillna(0).values
            for h in H:
                for cell in range(0, n - h, h):
                    idx = range(cell, min(cell + h, n - h))
                    bi = [i for i in idx if brk[i]]
                    if bi:
                        i = bi[0]; isb = 1
                    else:
                        i = cell; isb = 0
                        if not rc[i]:
                            continue
                    if not rc[i] and not isb:
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, year=pd.Timestamp(b["timestamp"].iloc[i]).year, h=h, brk=isb,
                                     r=r, depth=(c[i] / low20[i] - 1) if isb else np.nan,
                                     quiet=(q120[i] / q20[i]) if isb else np.nan,
                                     dayret=ret1[i], dd=(c[i] / hi20[i] - 1) if isb else np.nan,
                                     repeat=prevb[i], rec=(c[min(i+h, n-1)] > low20[i]) if isb else np.nan))
    df = pd.DataFrame(rows)
    out = {}
    t = []
    for h in H:
        d = df[df.h == h]
        a = d[d.brk == 1].r; o = d[d.brk == 0].r
        tt = stats.ttest_ind(a, o, equal_var=False)
        t.append(dict(h=h, n_brk=len(a), mean_brk=a.mean(), n_oth=len(o), mean_oth=o.mean(),
                      diff=a.mean() - o.mean(), welch_t=tt.statistic, share_up_brk=(a > 0).mean(),
                      share_back_above_low=d[d.brk == 1].rec.mean()))
    out["by_horizon"] = pd.DataFrame(t)
    d5 = df[(df.h == 5)]
    allm = d5.groupby("brk").r.mean()
    b5 = d5[d5.brk == 1].copy()
    b5["ex"] = b5.r - d5[d5.brk == 0].r.mean()
    out["brk5_by_coin"] = b5.groupby("coin").ex.agg(["count", "mean", "median"])
    out["brk5_by_year"] = b5.groupby("year").ex.agg(["count", "mean", "median"])
    for col in ["depth", "quiet", "dayret", "dd", "repeat"]:
        b5[col + "_q"] = pd.qcut(b5[col].rank(method="first"), 3, labels=["lo", "mid", "hi"]) if col != "repeat" else b5[col]
        out["brk5_by_" + col] = b5.groupby(col + "_q").agg(n=("ex", "size"), ex=("ex", "mean"), x=(col, "mean"))
    b10 = df[(df.h == 10) & (df.brk == 1)].copy()
    b10["ex"] = b10.r - df[(df.h == 10) & (df.brk == 0)].r.mean()
    b10["depth_q"] = pd.qcut(b10.depth.rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["brk10_by_depth"] = b10.groupby("depth_q").agg(n=("ex", "size"), ex=("ex", "mean"), x=("depth", "mean"))
    out["corr5"] = pd.Series({col: stats.spearmanr(b5[col], b5.r, nan_policy="omit").correlation for col in ["depth", "quiet", "dayret", "dd"]})
    return out
