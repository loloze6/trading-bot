def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    frames = []
    drift = {}
    for coin, ws in bars.items():
        for h in (1, 3, 5, 10):
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            up = c.diff() > 0; dn = c.diff() < 0
            vu = v.where(up).rolling(10, min_periods=1).mean()
            vd = v.where(dn).rolling(10, min_periods=1).mean()
            sk = np.log(vd / vu)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            f = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "sk": sk.values,
                              "rc": ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values,
                              "fc": b["forecast"].astype(float).values,
                              "year": ts.dt.year.values, "day": ts.dt.floor("D").values,
                              "ret10": (c / c.shift(10) - 1).values})
            for h in (1, 3, 5, 10):
                f[f"x{h}"] = (c.shift(-h) / c - 1 - drift[(coin, h)]).values
            frames.append(f)
    df = pd.concat(frames, ignore_index=True)
    out = {}

    def clus_t(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 5: return (len(s), np.nan, np.nan, 0)
        m = s[col].mean()
        g = (s[col] - m).groupby(s["day"]).sum()
        k = len(g)
        se = np.sqrt((g ** 2).sum() * k / (k - 1)) / len(s)
        return (len(s), m, m / se, k)

    rcdf = df[df["rc"]]
    hz = []
    for h in (1, 3, 5, 10):
        g = rcdf[(rcdf["pos"] % h == 0) & (rcdf["sk"] > 0)].copy(); g["s"] = -g[f"x{h}"]
        n, m, t, k = clus_t(g, "s")
        g2 = rcdf[(rcdf["pos"] % h == 0) & (rcdf["sk"] < 0)].copy(); g2["s"] = -g2[f"x{h}"]
        n2, m2, t2, k2 = clus_t(g2, "s")
        hz.append({"h": h, "n_pos": n, "days": k, "short_gain_pos": m, "t": t,
                   "n_neg": n2, "short_gain_neg": m2, "t_neg": t2})
    out["horizons_rising_calm"] = pd.DataFrame(hz)

    g3 = rcdf[rcdf["pos"] % 3 == 0].dropna(subset=["sk", "x3"]).copy()
    g3["s"] = -g3["x3"]
    g3["q"] = pd.qcut(g3["sk"], 5, labels=False, duplicates="drop")
    qt = []
    for q, s in g3.groupby("q"):
        n, m, t, k = clus_t(s, "s"); qt.append({"q": q, "sk_mean": s["sk"].mean(), "n": n, "short_gain": m, "t": t})
    out["sk_quintiles_3d"] = pd.DataFrame(qt)
    out["spearman_sk_vs_shortgain_3d"] = str(stats.spearmanr(g3["sk"], g3["s"]))

    p3 = g3[g3["sk"] > 0]
    for key, name in (("coin", "by_coin"), ("year", "by_year"), ("w", "by_window")):
        tt = []
        for kv, s in p3.groupby(key):
            n, m, t, k = clus_t(s, "s"); tt.append({key: kv, "n": n, "short_gain": m, "t": t})
        out[name + "_3d_pos"] = pd.DataFrame(tt)
    # prior 10-day return split among skew>0 cases
    p3 = p3.dropna(subset=["ret10"]).copy()
    p3["rq"] = pd.qcut(p3["ret10"], 3, labels=False)
    rt = []
    for q, s in p3.groupby("rq"):
        n, m, t, k = clus_t(s, "s"); rt.append({"ret10_tercile": q, "ret10_mean": s["ret10"].mean(), "n": n, "short_gain": m, "t": t})
    out["by_prior10d_return_3d_pos"] = pd.DataFrame(rt)
    a3 = df[(df["pos"] % 3 == 0) & (df["sk"] > 0)].copy(); a3["s"] = -a3["x3"]
    out["all_regimes_pos_3d"] = str(clus_t(a3, "s"))
    out["rc_share_of_bars"] = float(df["rc"].mean())
    return out
