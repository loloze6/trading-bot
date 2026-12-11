def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            lo30 = c.shift(1).rolling(30, min_periods=30).min()
            depth = c / lo30 - 1
            # 5-day prior return, 30-day prior return
            r5p = c / c.shift(5) - 1
            r30p = c / c.shift(30) - 1
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in [1, 3, 5, 10, 20]:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, n, h)
                for i in idx:
                    if not fa.iloc[i] or pd.isna(fwd.iloc[i]) or pd.isna(depth.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, depth=depth.iloc[i],
                                     sig=depth.iloc[i] < 0, fwd=fwd.iloc[i],
                                     r5p=r5p.iloc[i], r30p=r30p.iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    out = {}
    hz = []
    for h, g in df.groupby("h"):
        s = g[g.sig].fwd; o = g[~g.sig].fwd
        t = stats.ttest_ind(s, o, equal_var=False).statistic
        ts = s.mean() / (s.std() / np.sqrt(len(s)))
        hz.append(dict(h=h, n_sig=len(s), sig_mean=s.mean(), sig_t=ts, n_oth=len(o),
                       oth_mean=o.mean(), diff=s.mean() - o.mean(), welch=t,
                       sig_hit=(s > 0).mean()))
    out["by_horizon"] = pd.DataFrame(hz)
    g3 = df[df.h == 3].copy()
    # depth buckets including near-low (above low)
    g3["bucket"] = pd.cut(g3.depth, [-1, -0.10, -0.05, -0.02, 0, 0.03, 0.08, 0.2, 10])
    out["h3_by_depth"] = g3.groupby("bucket").fwd.agg(["count", "mean", "median"])
    g5 = df[df.h == 5].copy()
    g5["bucket"] = pd.cut(g5.depth, [-1, -0.10, -0.05, -0.02, 0, 0.03, 0.08, 0.2, 10])
    out["h5_by_depth"] = g5.groupby("bucket").fwd.agg(["count", "mean", "median"])
    out["h3_sig_by_coin"] = g3[g3.sig].groupby("coin").fwd.agg(["count", "mean"])
    out["h3_oth_by_coin"] = g3[~g3.sig].groupby("coin").fwd.agg(["count", "mean"])
    out["h3_sig_by_year"] = g3[g3.sig].groupby("year").fwd.agg(["count", "mean"])
    out["h3_oth_by_year"] = g3[~g3.sig].groupby("year").fwd.agg(["count", "mean"])
    # within signal: prior 5-day return grading
    s3 = g3[g3.sig].copy()
    s3["r5b"] = pd.qcut(s3.r5p, 3)
    out["h3_sig_by_prior5"] = s3.groupby("r5b").fwd.agg(["count", "mean"])
    s5 = g5[g5.sig].copy()
    s5["r5b"] = pd.qcut(s5.r5p, 3)
    out["h5_sig_by_prior5"] = s5.groupby("r5b").fwd.agg(["count", "mean"])
    # all FA bars by prior 5-day return (graded selloff)
    a3 = g3.copy(); a3["r5b"] = pd.qcut(a3.r5p, 5)
    out["h3_all_by_prior5"] = a3.groupby("r5b").fwd.agg(["count", "mean", "median"])
    a5 = g5.copy(); a5["r5b"] = pd.qcut(a5.r5p, 5)
    out["h5_all_by_prior5"] = a5.groupby("r5b").fwd.agg(["count", "mean", "median"])
    sl = stats.linregress(s3.depth, s3.fwd)
    out["h3_sig_slope_on_depth"] = f"slope {sl.slope:.3f} t {sl.slope/sl.stderr:.2f} n {len(s3)}"
    return out
