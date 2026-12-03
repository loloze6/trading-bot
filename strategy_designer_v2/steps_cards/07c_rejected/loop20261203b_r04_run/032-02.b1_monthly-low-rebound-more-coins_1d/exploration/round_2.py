def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            lo = b["low"].astype(float); hi = b["high"].astype(float)
            prior_low = c.shift(1).rolling(30, min_periods=30).min()
            depth = c / prior_low - 1
            lo30 = c.rolling(30, min_periods=30).min(); hi30 = c.rolling(30, min_periods=30).max()
            pos = (c - lo30) / (hi30 - lo30)  # 0 = at monthly low
            ret30 = c / c.shift(30) - 1
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for i in range(n):
                rec = dict(coin=coin, win=w, i=i, fa=bool(fa.iloc[i]), depth=depth.iloc[i],
                           pos=pos.iloc[i], ret30=ret30.iloc[i],
                           year=pd.Timestamp(b["timestamp"].iloc[i]).year)
                for h in (3, 5, 10):
                    rec[f"r{h}"] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < n else np.nan
                    rec[f"g{h}"] = (i % h == 0)
                rows.append(rec)
    df = pd.DataFrame(rows).dropna(subset=["depth", "pos"])
    fa = df[df.fa].copy()
    out = {}
    out["fa_days_by_coin_year"] = fa.groupby(["coin", "year"]).size().unstack(fill_value=0)
    cases = fa[fa.depth < 0]
    out["fa_cases_all_bars"] = cases.groupby(["coin", "year"])[["r3", "r5", "r10"]].agg(["count", "mean"])
    # episodes: consecutive case bars within 10 bars = one episode
    ep = []
    for (cn, w), g in cases.groupby(["coin", "win"]):
        idx = g.i.values; e = 0; last = -99
        for k in idx:
            if k - last > 10: e += 1
            last = k
            ep.append((cn, w, k, e))
    out["n_episodes"] = len(set((a, b_, d) for a, b_, _, d in ep))
    # graded: position in 30-day range, fa, every grid
    res = []
    for h in (3, 5, 10):
        d = fa[fa[f"g{h}"]].dropna(subset=[f"r{h}"]).copy()
        d["posq"] = pd.cut(d.pos, [-0.01, 0.1, 0.3, 0.6, 1.01])
        g = d.groupby("posq")[f"r{h}"].agg(["count", "mean"])
        g["h"] = h
        res.append(g.reset_index())
        rho, p = stats.spearmanr(d.pos, d[f"r{h}"])
        out[f"spearman_pos_r{h}"] = f"rho {rho:.3f} p {p:.3f} n {len(d)}"
        near = d[d.pos <= 0.1][f"r{h}"]; far = d[d.pos > 0.1][f"r{h}"]
        out[f"welch_near_minus_far_r{h}"] = f"t {stats.ttest_ind(near, far, equal_var=False).statistic:.2f} near {near.mean():.4f} n{len(near)} far {far.mean():.4f} n{len(far)}"
    out["fa_by_pos_bucket"] = pd.concat(res)
    # graded by 30-day return in fa, h=5 grid
    d = fa[fa.g5].dropna(subset=["r5", "ret30"]).copy()
    d["q"] = pd.qcut(d.ret30, 4)
    out["fa_h5_by_ret30"] = d.groupby("q").r5.agg(["count", "mean"])
    d = fa[fa.g10].dropna(subset=["r10", "ret30"]).copy()
    d["q"] = pd.qcut(d.ret30, 4)
    out["fa_h10_by_ret30"] = d.groupby("q").r10.agg(["count", "mean"])
    out["fa_h5_by_year"] = fa[fa.g5].groupby("year").r5.agg(["count", "mean"])
    return out
