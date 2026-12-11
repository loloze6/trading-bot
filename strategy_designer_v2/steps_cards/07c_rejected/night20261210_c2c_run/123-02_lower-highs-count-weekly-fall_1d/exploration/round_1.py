def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            hi = b["high"].values; c = b["close"].values; lo = b["low"].values
            n = len(b)
            lh = pd.Series(np.r_[np.nan, (hi[1:] < hi[:-1]).astype(float)])
            cnt = lh.rolling(10).sum().values
            ret10 = pd.Series(c).pct_change(10).values
            for h in (1, 3, 7, 14):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i,
                        year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                        fa=(b["regime_trend"].iloc[i] == "falling") and (b["regime_agitation"].iloc[i] == "agitated"),
                        cnt=cnt[i], r10=ret10[i], fut=c[i + h] / c[i] - 1,
                        fut2=(c[i + h] / c[i + 1] - 1) if h > 1 else np.nan))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fut"].transform("mean")
    d["short_unus"] = -(d["fut"] - d["drift"])
    fa = d[d.fa & d.cnt.notna()].copy()
    fa["cntb"] = pd.cut(fa.cnt, [-1, 3, 4, 5, 6, 7, 10])
    out = {}
    def agg(g):
        x = g["short_unus"]
        return pd.Series({"n": len(x), "mean_short_unus": x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan, "mean_fut": g["fut"].mean()})
    for h in (1, 3, 7, 14):
        out[f"by_count_h{h}"] = fa[fa.h == h].groupby("cntb", observed=True).apply(agg)
    f7 = fa[fa.h == 7]
    out["h7_by_coin"] = f7.groupby("coin").apply(agg)
    out["h7_by_year"] = f7.groupby("year").apply(agg)
    corr = {}
    for h in (1, 3, 7, 14):
        g = fa[fa.h == h]
        r = stats.pearsonr(g.cnt, g.short_unus); corr[f"cnt_h{h}"] = f"r={r[0]:.3f} p={r[1]:.3f} n={len(g)}"
        gg = g.dropna(subset=["r10"])
        r = stats.pearsonr(gg.r10, gg.short_unus); corr[f"r10_h{h}"] = f"r={r[0]:.3f} p={r[1]:.3f}"
    out["corr"] = pd.Series(corr)
    f7b = f7.dropna(subset=["r10"]).copy()
    f7b["r10q"] = pd.qcut(f7b.r10, 5)
    out["h7_by_ret10"] = f7b.groupby("r10q", observed=True).apply(agg)
    # all-regime count effect for comparison
    al = d[(d.h == 7) & d.cnt.notna()].copy()
    al["cntb"] = pd.cut(al.cnt, [-1, 3, 4, 5, 6, 7, 10])
    out["h7_count_all_regimes"] = al.groupby("cntb", observed=True).apply(agg)
    return out
