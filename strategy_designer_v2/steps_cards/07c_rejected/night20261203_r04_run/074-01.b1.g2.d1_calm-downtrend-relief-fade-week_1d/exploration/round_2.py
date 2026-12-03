def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        acc = {h: [] for h in (1, 2, 3, 5, 10)}
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            for h in acc:
                idx = np.arange(0, n - h, h)
                acc[h] += list(c[idx + h] / c[idx] - 1)
            r = np.r_[np.nan, c[1:] / c[:-1] - 1]
            absr = pd.Series(np.abs(r)).rolling(30, min_periods=20).mean().values
            runlen = np.zeros(n); k = 0
            for t in range(1, n):
                k = k + 1 if r[t] < 0 else 0
                runlen[t] = k
            for t in range(2, n):
                L = int(runlen[t-1])
                if not (r[t] > 0 and L > 0) or t - 1 - L < 0: continue
                if b["regime_trend"].iloc[t] != "falling" or b["regime_agitation"].iloc[t] != "calm": continue
                depth = (1 - c[t-1] / c[t-1-L]) / absr[t] if absr[t] > 0 else np.nan
                rows.append(dict(coin=coin, w=w, pos=t, day=pd.Timestamp(b["timestamp"].iloc[t]).floor("D"),
                                 year=pd.Timestamp(b["timestamp"].iloc[t]).year, rl=L, depth=depth,
                                 runret=c[t-1] / c[t-1-L] - 1, r0=r[t],
                                 **{f"f{h}": (c[t+h] / c[t] - 1 if t + h < n else np.nan) for h in acc}))
        drift[coin] = {h: np.mean(acc[h]) for h in acc}
    e = pd.DataFrame(rows)
    for h in (1, 2, 3, 5, 10):
        e[f"u{h}"] = -(e[f"f{h}"] - e.coin.map(lambda x: drift[x][h]))
    def ct(s, days):
        df = pd.DataFrame({"v": s, "d": days}).dropna()
        m = df.v.mean(); g = (df.v - m).groupby(df.d).sum(); G = len(g)
        se = np.sqrt((g ** 2).sum() * G / max(G - 1, 1)) / len(df)
        return m, m / se if se > 0 else np.nan, len(df), G
    out = {}
    res = []
    for h in (1, 2, 3, 5, 10):
        g = e[e.pos % h == 0] if h > 1 else e
        for lab, sub in [("all", g), ("depth_top_half", g[g.depth >= e.depth.median()]),
                         ("depth_top_q", g[g.depth >= e.depth.quantile(.75)]), ("rl>=3", g[g.rl >= 3])]:
            m, t, n_, G = ct(sub[f"u{h}"], sub.day)
            x = sub[["depth", f"u{h}"]].dropna()
            sl = stats.linregress(x.depth, x[f"u{h}"]) if len(x) > 5 else None
            res.append(dict(h=h, grp=lab, mean_unusual_short=m, t_clu=t, n=n_, days=G,
                            slope_depth=sl.slope if sl else np.nan, t_slope=sl.slope / sl.stderr if sl else np.nan))
    out["unusual_short_by_h"] = pd.DataFrame(res)
    e["dq"] = pd.qcut(e.depth, 4, labels=False, duplicates="drop")
    out["depthq_by_window_u1"] = e.pivot_table(index="w", columns="dq", values="u1", aggfunc="mean")
    out["depthq_by_window_n"] = e.pivot_table(index="w", columns="dq", values="u1", aggfunc="size")
    out["depthq_by_coin_u1"] = e.pivot_table(index="coin", columns="dq", values="u1", aggfunc="mean")
    out["depthq_by_year_u3"] = e.pivot_table(index="year", columns="dq", values="u3", aggfunc="mean")
    # spearman of depth on next-day move
    x = e[["depth", "u1", "u3"]].dropna()
    out["spearman_depth_u1"] = float(stats.spearmanr(x.depth, x.u1).correlation)
    out["spearman_depth_u3"] = float(stats.spearmanr(x.depth, x.u3).correlation)
    # run's raw return as grade
    e["rq"] = pd.qcut(e.runret, 4, labels=False, duplicates="drop")
    out["by_runret_q"] = e.groupby("rq").agg(n=("u1", "size"), runret=("runret", "mean"), u1=("u1", "mean"), u2=("u2", "mean"), u3=("u3", "mean"), u5=("u5", "mean"))
    out["share_u1_pos_by_dq"] = e.groupby("dq").u1.apply(lambda s: (s > 0).mean())
    return out
