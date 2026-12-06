def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            r14 = c / c.shift(14) - 1
            z = r14 / (sd30 * np.sqrt(14))
            r60 = c / c.shift(60) - 1
            n = len(b)
            for h in H:
                fr = c.shift(-h) / c - 1
                b["f%d" % h] = fr
            b["z"] = z; b["r60"] = r60; b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos"] = np.arange(n)
            b["fc"] = b["forecast"]
            rows.append(b[["coin", "win", "year", "pos", "z", "r60", "fc", "regime_trend", "regime_agitation"] + ["f%d" % h for h in H]])
    A = pd.concat(rows, ignore_index=True)
    # normal drift per coin per horizon from non-overlapping grid over all windows
    for h in H:
        g = A[A.pos % h == 0]
        drift[h] = g.groupby("coin")["f%d" % h].mean()
    out = {}
    fc_ = A[(A.regime_trend == "falling") & (A.regime_agitation == "calm")].copy()
    out["share falling calm bars"] = len(fc_) / len(A)
    res = []
    for h in H:
        g = fc_[(fc_.pos % h == 0)].dropna(subset=["z", "f%d" % h]).copy()
        g["ex"] = g["f%d" % h] - g.coin.map(drift[h])
        neg = g[g.z < 0]
        sl = stats.linregress(neg.z, neg.ex) if len(neg) > 5 else None
        sl_all = stats.linregress(g.z, g.ex)
        res.append({"h": h, "n_all": len(g), "n_neg": len(neg),
                    "mean_ex_neg": neg.ex.mean(), "t_ex_neg": stats.ttest_1samp(neg.ex, 0).statistic,
                    "mean_ex_pos": g[g.z >= 0].ex.mean(), "n_pos": (g.z >= 0).sum(),
                    "slope_neg": sl.slope, "t_slope_neg": sl.slope / sl.stderr,
                    "t_slope_all": sl_all.slope / sl_all.stderr})
    out["by horizon (falling calm, z recomputed)"] = pd.DataFrame(res)
    g = fc_[(fc_.pos % 5 == 0)].dropna(subset=["z", "f5"]).copy()
    g["ex"] = g["f5"] - g.coin.map(drift[5])
    g["zb"] = pd.cut(g.z, [-99, -2, -1.5, -1, -0.5, 0, 0.5, 1, 99])
    out["5d excess by z bucket"] = g.groupby("zb").ex.agg(["count", "mean", "median", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    out["5d excess neg z by coin"] = g[g.z < 0].groupby("coin").ex.agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    out["5d excess neg z by year"] = g[g.z < 0].groupby("year").ex.agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    g10 = fc_[(fc_.pos % 10 == 0)].dropna(subset=["z", "f10"]).copy()
    g10["ex"] = g10["f10"] - g10.coin.map(drift[10])
    g10["zb"] = pd.cut(g10.z, [-99, -1.5, -1, -0.5, 0, 99])
    out["10d excess by z bucket"] = g10.groupby("zb").ex.agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    # 60d return depth within falling calm
    g["r60b"] = pd.qcut(g.r60, 4)
    out["5d excess by 60d return quartile (fc)"] = g.groupby("r60b").ex.agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    out["drift 5d per coin"] = drift[5]
    return out
