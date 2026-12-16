def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            n = len(b)
            for h in H:
                idx = np.arange(0, n - h, h)
                allr[h] += list(c.values[idx + h] / c.values[idx] - 1)
            ret1 = c.pct_change()
            vr = v / v.shift(1).rolling(20).mean()
            up = (ret1 > 0).astype(float); dn = (ret1 < 0).astype(float)
            dshare10 = (v * dn).rolling(10).sum() / v.rolling(10).sum()
            dshare20 = (v * dn).rolling(20).sum() / v.rolling(20).sum()
            ret10 = c / c.shift(10) - 1
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(n), "ts": b["timestamp"],
                               "ret1": ret1, "vr": vr, "ds10": dshare10, "ds20": dshare20, "ret10": ret10,
                               "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                               "year": pd.to_datetime(b["timestamp"]).dt.year})
            for h in H:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
        drift[coin] = {h: np.mean(allr[h]) for h in H}
    D = pd.concat(rows, ignore_index=True)
    for h in H:
        D[f"u{h}"] = D[f"f{h}"] - D["coin"].map({k: v[h] for k, v in drift.items()})
    D["day"] = pd.to_datetime(D["ts"]).dt.floor("D")
    R = D[D["rc"]].copy()
    out = {}
    def tday(s, days):
        g = pd.Series(s.values).groupby(days.values).sum()
        n = len(s); m = s.mean()
        dev = pd.Series((s - m).values).groupby(days.values).sum()
        G = len(dev)
        se = np.sqrt((dev**2).sum() * G / (G - 1)) / n if G > 1 else np.nan
        return m, m / se if se else np.nan, n, G
    res = []
    for h in H:
        g = R[(R["pos"] % h == 0)].dropna(subset=[f"u{h}", "vr", "ret1", "ds10"])
        for name, sub in [("all rc", g), ("down day", g[g.ret1 < 0]), ("up day", g[g.ret1 > 0])]:
            m, t, n, G = tday(sub[f"u{h}"], sub["day"])
            res.append((h, name, round(m*100, 3), round(t, 2), n, G))
        dd = g[g.ret1 < 0]
        for q, sub in dd.groupby(pd.qcut(dd["vr"], 3, labels=["lowvol", "midvol", "highvol"])):
            m, t, n, G = tday(sub[f"u{h}"], sub["day"])
            res.append((h, "down " + q, round(m*100, 3), round(t, 2), n, G))
        uu = g[g.ret1 > 0]
        for q, sub in uu.groupby(pd.qcut(uu["vr"], 3, labels=["lowvol", "midvol", "highvol"])):
            m, t, n, G = tday(sub[f"u{h}"], sub["day"])
            res.append((h, "up " + q, round(m*100, 3), round(t, 2), n, G))
        for q, sub in g.groupby(pd.qcut(g["ds10"], 3, labels=["ds10 low", "ds10 mid", "ds10 high"])):
            m, t, n, G = tday(sub[f"u{h}"], sub["day"])
            res.append((h, q, round(m*100, 3), round(t, 2), n, G))
    out["by horizon and group (mean unusual %, t, n, days)"] = pd.DataFrame(res, columns=["h", "group", "mean%", "t", "n", "days"])
    sp = []
    for h in H:
        g = R[(R["pos"] % h == 0)].dropna(subset=[f"u{h}", "vr", "ds10", "ds20", "ret10"])
        dd = g[g.ret1 < 0]
        for x in ["vr", "ds10", "ds20", "ret10", "ret1"]:
            r1, p1 = stats.spearmanr(g[x], g[f"u{h}"])
            sp.append((h, x, "all", round(r1, 3), round(p1, 3), len(g)))
        r1, p1 = stats.spearmanr(dd["vr"], dd[f"u{h}"]); sp.append((h, "vr", "down", round(r1, 3), round(p1, 3), len(dd)))
    out["spearman"] = pd.DataFrame(sp, columns=["h", "x", "set", "rho", "p", "n"])
    g = R[(R["pos"] % 3 == 0)].dropna(subset=["u3", "vr", "ret1"])
    dd = g[g.ret1 < 0]
    out["down day u3 by coin"] = dd.groupby("coin")["u3"].agg(["mean", "count"])
    out["down day u3 by year"] = dd.groupby("year")["u3"].agg(["mean", "count"])
    hv = dd[dd.vr > dd.vr.median()]
    out["heavy down day u3 by year"] = hv.groupby("year")["u3"].agg(["mean", "count"])
    return out
