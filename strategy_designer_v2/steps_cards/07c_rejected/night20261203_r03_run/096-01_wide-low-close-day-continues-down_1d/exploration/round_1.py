def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    hs = [1, 2, 3, 5, 10, 20]
    rows = []
    allret = {h: {} for h in hs}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            rng = b["high"] - b["low"]
            base = rng.shift(1).rolling(30, min_periods=20).mean()
            ret1 = b["close"].pct_change()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "down": ret1 < 0,
                "score": (b["high"] - b["close"]) / base,
                "width": rng / base,
                "cloc": (b["close"] - b["low"]) / rng.replace(0, np.nan),
                "ret1": ret1,
            })
            for h in hs:
                df[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
                g = df[(df.pos % h == 0)][f"f{h}"].dropna()
                allret[h].setdefault(coin, []).extend(g.tolist())
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = {h: {c: np.mean(v) for c, v in allret[h].items()} for h in hs}
    out = {}
    # per horizon: rising calm down days, by score quintile, unusual short move
    res = []
    for h in hs:
        g = d[(d.pos % h == 0) & d.rc & d.down].dropna(subset=[f"f{h}", "score"]).copy()
        g["u"] = -(g[f"f{h}"] - g.coin.map(drift[h]))
        ga = d[(d.pos % h == 0) & d.rc].dropna(subset=[f"f{h}"]).copy()
        ga["u"] = -(ga[f"f{h}"] - ga.coin.map(drift[h]))
        q = pd.qcut(g.score, 3, labels=False)
        r = {"h": h, "n": len(g), "u_down": g.u.mean(), "t_down": stats.ttest_1samp(g.u, 0).statistic,
             "u_allRC": ga.u.mean(), "n_allRC": len(ga)}
        for k in range(3):
            s = g.u[q == k]
            r[f"u_q{k}"] = s.mean(); r[f"t_q{k}"] = stats.ttest_1samp(s, 0).statistic
        r["corr_score_u"] = stats.spearmanr(g.score, g.u).correlation
        res.append(r)
    out["by_horizon_downdays_RC"] = pd.DataFrame(res).round(4)
    # horizon 5: by coin, year, and by width vs close location
    h = 5
    g = d[(d.pos % h == 0) & d.rc & d.down].dropna(subset=[f"f{h}", "score"]).copy()
    g["u"] = -(g[f"f{h}"] - g.coin.map(drift[h]))
    out["h5_by_coin"] = g.groupby("coin").u.agg(["count", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["h5_by_year"] = g.groupby("year").u.agg(["count", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    g["wq"] = pd.qcut(g.width, 3, labels=["narrow", "mid", "wide"])
    g["cq"] = pd.cut(g.cloc, [-0.01, 0.33, 0.67, 1.01], labels=["lowclose", "midclose", "highclose"])
    out["h5_width_x_closeloc_mean"] = g.pivot_table(index="wq", columns="cq", values="u", aggfunc="mean").round(4)
    out["h5_width_x_closeloc_n"] = g.pivot_table(index="wq", columns="cq", values="u", aggfunc="count")
    # down day size against base (ret1 / base range proxy)
    g["dropq"] = pd.qcut(g.ret1, 3, labels=["bigdrop", "middrop", "smalldrop"])
    out["h5_by_drop_size"] = g.groupby("dropq").u.agg(["count", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["rc_share_days"] = d.rc.mean()
    return out
