def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (5, 10, 20):
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd60 = r.rolling(60, min_periods=30).std()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            f["ts"] = pd.to_datetime(b["timestamp"])
            f["yr"] = f["ts"].dt.year
            f["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            f["z1"] = r / sd60
            f["dma50"] = (c / c.rolling(50, min_periods=30).mean() - 1) / sd60
            f["dma20"] = (c / c.rolling(20, min_periods=15).mean() - 1) / sd60
            f["dhi20"] = (c / c.rolling(20, min_periods=10).max() - 1) / sd60
            f["mn20"] = (c / c.rolling(20, min_periods=10).min() - 1) / sd60
            f["sumneg5"] = r.clip(upper=0).rolling(5).sum() / sd60
            for h in (5, 10, 20):
                fr = c.shift(-h) / c - 1
                f[f"u{h}"] = -(fr - drift[(coin, h)])
                f[f"t{h}"] = -fr
                f[f"g{h}"] = (f["pos"] % h == 0)
            rows.append(f)
    F = pd.concat(rows, ignore_index=True)
    rc = F[F.rc].copy()
    def ct(d, col):
        n = len(d)
        if n < 3: return np.nan, np.nan, n
        m = d[col].mean()
        dev = d.groupby(d["ts"].dt.floor("D"))[col].apply(lambda x: (x - m).sum())
        G = len(dev)
        se = np.sqrt((dev**2).sum()) / n * np.sqrt(G / max(G - 1, 1))
        return m, (m / se if se > 0 else np.nan), n
    out = {}
    tab = []
    for feat in ["dma50", "dma20", "dhi20", "mn20", "z1", "sumneg5"]:
        for h in (5, 10, 20):
            d = rc[rc[f"g{h}"]].dropna(subset=[f"u{h}", feat])
            # graded: slope of u on -feat (more negative feat = stronger short situation)
            x = -d[feat]; y = d[f"u{h}"]
            sl = stats.linregress(x, y)
            q = pd.qcut(d[feat].rank(method="first"), 4, labels=[1, 2, 3, 4])
            m1, t1, n1 = ct(d[q == 1], f"u{h}")
            m4, t4, n4 = ct(d[q == 4], f"u{h}")
            mt, tt, _ = ct(d[q == 1], f"t{h}")
            tab.append((feat, h, sl.slope, sl.slope / sl.stderr, len(d), m1, t1, mt, tt, n1, m4, t4))
    out["graded short slope and quartiles"] = pd.DataFrame(tab, columns=["feat", "h", "slope", "t_slope", "n", "q1_u", "q1_t", "q1_total", "q1_tot_t", "n_q1", "q4_u", "q4_t"]).round(4)
    # all-bar (overlapping) robustness for dma50 h10: spearman by coin and by year
    d = rc.dropna(subset=["u10", "dma50"])
    rb = []
    for k, g in d.groupby("coin"):
        if len(g) > 30:
            rb.append(("coin " + k, stats.spearmanr(g["dma50"], g["u10"])[0], len(g)))
    for k, g in d.groupby("yr"):
        if len(g) > 30:
            rb.append(("year " + str(k), stats.spearmanr(g["dma50"], g["u10"])[0], len(g)))
    out["dma50 vs u10 rho by coin/year (overlapping bars)"] = pd.DataFrame(rb, columns=["grp", "rho", "bars"]).round(3)
    # grid offsets robustness for dma50 h10 bottom tercile
    ofs = []
    for o in range(10):
        dd = rc[(rc.pos % 10 == o)].dropna(subset=["u10", "dma50"])
        q = pd.qcut(dd["dma50"].rank(method="first"), 3, labels=[1, 2, 3])
        m, t, n = ct(dd[q == 1], "u10")
        rho = stats.spearmanr(dd["dma50"], dd["u10"])[0]
        ofs.append((o, m, t, n, rho))
    out["dma50 h10 by grid offset"] = pd.DataFrame(ofs, columns=["off", "lo_u", "lo_t", "n", "rho"]).round(4)
    out["dma50 distribution in rc"] = rc["dma50"].describe().round(3)
    return out
