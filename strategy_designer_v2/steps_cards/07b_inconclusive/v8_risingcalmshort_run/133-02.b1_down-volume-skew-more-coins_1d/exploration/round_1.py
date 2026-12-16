def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        # coin mean h-return over non-overlapping grid of all windows
        for h in (1, 3, 5, 10):
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            up = c.diff() > 0; dn = c.diff() < 0
            vu = (v.where(up)).rolling(10, min_periods=1).mean()
            vd = (v.where(dn)).rolling(10, min_periods=1).mean()
            skew = np.log(vd / vu)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            ts = pd.to_datetime(b["timestamp"])
            for i in range(len(b)):
                r = {"coin": coin, "w": w, "pos": i, "skew": skew.iloc[i], "rc": bool(rc.iloc[i]),
                     "fc": b["forecast"].iloc[i], "year": ts.iloc[i].year, "day": ts.iloc[i].normalize()}
                for h in (1, 3, 5, 10):
                    if i + h < len(b):
                        r[f"x{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]
                    else:
                        r[f"x{h}"] = np.nan
                rows.append(r)
    df = pd.DataFrame(rows)
    out = {}

    def clus_t(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 5: return (len(s), np.nan, np.nan)
        m = s[col].mean()
        g = (s[col] - m).groupby(s["day"]).sum()
        k = len(g)
        se = np.sqrt((g ** 2).sum() * k / (k - 1)) / len(s)
        return (len(s), m, m / se)

    rcdf = df[df.rc]
    # horizon table, short cases (skew>0) on own grid, signed for short (-excess)
    hz = []
    for h in (1, 3, 5, 10):
        g = rcdf[(rcdf.pos % h == 0) & (rcdf.skew > 0)].copy()
        g["s"] = -g[f"x{h}"]
        n, m, t = clus_t(g, "s")
        g2 = rcdf[(rcdf.pos % h == 0) & (rcdf.skew < 0)].copy()
        g2["s"] = -g2[f"x{h}"]
        n2, m2, t2 = clus_t(g2, "s")
        hz.append({"h": h, "n_skewpos": n, "short_gain_skewpos": m, "t": t,
                   "n_skewneg": n2, "short_gain_skewneg": m2, "t_neg": t2})
    out["horizons_rising_calm"] = pd.DataFrame(hz)

    g3 = rcdf[(rcdf.pos % 3 == 0)].dropna(subset=["skew", "x3"]).copy()
    g3["s"] = -g3["x3"]
    g3["q"] = pd.qcut(g3["skew"], 5, labels=False)
    qt = []
    for q, s in g3.groupby("q"):
        n, m, t = clus_t(s, "s"); qt.append({"q": q, "skew_mean": s.skew.mean(), "n": n, "short_gain": m, "t": t})
    out["skew_quintiles_3d"] = pd.DataFrame(qt)
    out["spearman_skew_vs_shortgain_3d"] = str(stats.spearmanr(g3["skew"], g3["s"]))

    p3 = g3[g3.skew > 0]
    ct = []
    for c_, s in p3.groupby("coin"):
        n, m, t = clus_t(s, "s"); ct.append({"coin": c_, "n": n, "short_gain": m, "t": t})
    out["by_coin_3d_skewpos"] = pd.DataFrame(ct)
    yt = []
    for y, s in p3.groupby("year"):
        n, m, t = clus_t(s, "s"); yt.append({"year": y, "n": n, "short_gain": m, "t": t})
    out["by_year_3d_skewpos"] = pd.DataFrame(yt)
    wt = []
    for w_, s in p3.groupby("w"):
        n, m, t = clus_t(s, "s"); wt.append({"w": w_, "n": n, "short_gain": m, "t": t})
    out["by_window_3d_skewpos"] = pd.DataFrame(wt)
    # all-regime comparison
    a3 = df[(df.pos % 3 == 0) & (df.skew > 0)].copy(); a3["s"] = -a3["x3"]
    out["all_regimes_skewpos_3d"] = str(clus_t(a3, "s"))
    out["rc_share_of_bars"] = df.rc.mean()
    return out
