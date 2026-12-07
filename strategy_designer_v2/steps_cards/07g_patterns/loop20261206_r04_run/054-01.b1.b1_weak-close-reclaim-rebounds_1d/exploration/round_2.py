def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 40: continue
            c, h, l, v = b["close"], b["high"], b["low"], b["volume"]
            lr = np.log(c).diff()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            f["fwd"] = c.shift(-H) / c - 1
            f["vlm_rel"] = v / v.rolling(20).mean()
            f["vlm_rel5"] = v.rolling(5).mean() / v.rolling(30).mean()
            f["dist_low30"] = c / l.shift(1).rolling(30).min() - 1
            rng = (h - l) / c
            f["rng_rel"] = rng / rng.rolling(20).mean()
            f["r1"] = c.pct_change()
            f["down_vlm"] = f["vlm_rel"] * (f["r1"] < 0)
            f["up_vlm"] = f["vlm_rel"] * (f["r1"] > 0)
            f["vol20"] = lr.rolling(20).std()
            f["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            f["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    fa = d[d.fa & d.fwd.notna()]
    out = {}
    feats = ["vlm_rel", "vlm_rel5", "dist_low30", "rng_rel", "down_vlm", "up_vlm", "vol20", "r1"]
    res = {}
    for ft in feats:
        rhos = []; ts = []; ns = []
        for off in range(H):
            g = fa[(fa.pos % H) == off][[ft, "fwd"]].dropna()
            if len(g) < 10: continue
            rho = stats.spearmanr(g[ft], g.fwd)[0]
            hi = g[g[ft] >= g[ft].median()].fwd; lo = g[g[ft] < g[ft].median()].fwd
            rhos.append(rho); ts.append(stats.ttest_ind(hi, lo, equal_var=False).statistic); ns.append(len(g))
        res[ft] = (np.mean(ns), np.mean(rhos), np.min(rhos), np.max(rhos), np.mean(ts), int(np.sum(np.array(rhos) > 0)))
    out["by_offset_fa"] = pd.DataFrame(res, index=["n_per_grid", "rho_mean", "rho_min", "rho_max", "t_hi_lo_mean", "offsets_rho_pos"]).T
    # vlm_rel by coin and by year (offset 0..9 pooled, counted per offset grid then averaged)
    g = fa.dropna(subset=["vlm_rel"])
    g = g.assign(hi=g.vlm_rel >= g.vlm_rel.median())
    out["vlm_hi_lo_by_coin"] = g.groupby(["coin", "hi"]).fwd.mean().unstack()
    out["vlm_hi_lo_by_year"] = g.groupby(["year", "hi"]).fwd.mean().unstack()
    g2 = fa.dropna(subset=["dist_low30"])
    g2 = g2.assign(q=pd.qcut(g2.dist_low30, 4, labels=False))
    out["dist_low30_q_by_coin"] = g2.groupby(["coin", "q"]).fwd.mean().unstack()
    out["dist_low30_q_by_year"] = g2.groupby(["year", "q"]).fwd.mean().unstack()
    return out
