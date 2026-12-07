def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 40: continue
            c, h, l, o, v = b["close"], b["high"], b["low"], b["open"], b["volume"]
            lr = np.log(c).diff()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            f["fwd"] = c.shift(-H) / c - 1
            f["r1"] = c.pct_change()
            f["r5"] = c / c.shift(5) - 1
            f["r20"] = c / c.shift(20) - 1
            low30 = l.shift(1).rolling(30).min()
            f["pierce"] = (l < low30).astype(float).where(low30.notna())
            f["reclaim"] = ((l < low30) & (c >= low30)).astype(float).where(low30.notna())
            f["broke"] = ((l < low30) & (c < low30)).astype(float).where(low30.notna())
            f["dist_low30"] = c / low30 - 1
            f["dist_high30"] = c / h.shift(1).rolling(30).max() - 1
            rng = (h - l) / c
            f["rng_rel"] = rng / rng.rolling(20).mean()
            f["clv"] = ((c - l) / (h - l)).where(h > l)
            f["volratio"] = lr.rolling(10).std() / lr.rolling(60).std()
            f["vlm_rel"] = v / v.rolling(20).mean()
            f["vol20"] = lr.rolling(20).std()
            f["z5"] = f["r5"] / (lr.rolling(60).std() * np.sqrt(5))
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    allgrid = d[(d.pos % H == 0) & d.fwd.notna()]
    drift = allgrid.fwd.mean()
    fa = d[d.fa & d.fwd.notna()]
    grid = fa[fa.pos % H == 0]
    out = {}
    out["base"] = pd.Series({"all_grid_mean": drift, "all_grid_n": len(allgrid),
                             "fa_grid_mean": grid.fwd.mean(), "fa_grid_n": len(grid),
                             "fa_grid_t": stats.ttest_1samp(grid.fwd, 0).statistic,
                             "fa_coindays": len(fa)})
    out["fa_grid_by_coin"] = grid.groupby("coin").fwd.agg(["count", "mean"])
    out["fa_grid_by_win"] = grid.groupby("win").fwd.agg(["count", "mean"])
    # graded features on grid (spearman) and quintiles
    feats = ["r1", "r5", "r20", "z5", "dist_low30", "dist_high30", "rng_rel", "clv", "volratio", "vlm_rel", "vol20"]
    sp = {}
    q = {}
    for ft in feats:
        g = grid[[ft, "fwd"]].dropna()
        rho, p = stats.spearmanr(g[ft], g.fwd)
        sp[ft] = (len(g), rho, p)
        try:
            qq = pd.qcut(g[ft], 5, labels=False, duplicates="drop")
            m = g.groupby(qq).fwd.mean()
            q[ft] = m.values.tolist() + [np.nan] * (5 - len(m))
        except Exception:
            pass
    out["spearman_grid"] = pd.DataFrame(sp, index=["n", "rho", "p"]).T
    out["quintile_means_grid"] = pd.DataFrame(q, index=["q1", "q2", "q3", "q4", "q5"]).T
    # every-day (overlapping, informative only) to see event sets
    ev = {}
    for name, m in [("reclaim", fa.reclaim == 1), ("broke", fa.broke == 1), ("pierce", fa.pierce == 1),
                    ("none", fa.pierce == 0)]:
        s = fa[m]
        # thin events: one per 10-day grid cell per coin-window
        s = s.assign(cell=s.pos // H).groupby(["coin", "win", "cell"]).first()
        ev[name] = (len(s), s.fwd.mean(), s.fwd.median(), (s.fwd > 0).mean(),
                    stats.ttest_ind(s.fwd, grid.fwd, equal_var=False).statistic if len(s) > 2 else np.nan)
    out["events_vs_fa_grid"] = pd.DataFrame(ev, index=["n", "mean", "median", "share_up", "welch_t"]).T
    # within reclaim: clv tertiles
    r = fa[fa.reclaim == 1].assign(cell=lambda x: x.pos // H).groupby(["coin", "win", "cell"]).first()
    r = r.dropna(subset=["clv"])
    out["reclaim_by_clv_tertile"] = r.groupby(pd.qcut(r.clv, 3, labels=False)).fwd.agg(["count", "mean"])
    out["reclaim_by_r20_tertile"] = r.groupby(pd.qcut(r.r20, 3, labels=False)).fwd.agg(["count", "mean"])
    out["fa_grid_by_weekday"] = grid.groupby("wd").fwd.agg(["count", "mean"])
    return out
