def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=15).std()
            b["z1"] = r1 / sd30
            hh = b["high"].rolling(20, min_periods=10).max()
            b["dhigh"] = (c / hh - 1) / sd30
            hh60 = b["high"].rolling(60, min_periods=30).max()
            b["dhigh60"] = (c / hh60 - 1) / sd30
            dn = (r1 < 0).astype(int)
            b["downrun"] = dn.groupby((dn == 0).cumsum()).cumsum()
            b["sdratio"] = sd30 / r1.rolling(90, min_periods=45).std()
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in (2, 5, 10, 18, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["f3_20"] = c.shift(-20) / c.shift(-2) - 1
            b["pos"] = np.arange(len(b)); b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)

    def clus_t(x, col):
        s = x.groupby("day")[col].sum(); n = x.groupby("day")[col].size()
        G = len(s); m = x[col].mean()
        e = (x[col] - m).groupby(x["day"]).sum()
        se = np.sqrt((e**2).sum() * G / (G - 1)) / len(x)
        return m, m / se, len(x), G

    res = []
    for h in (5, 10, 20):
        g = d[(d.pos % h == 0) & d[f"f{h}"].notna()].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = -(g[f"f{h}"] - g["coin"].map(drift))
        gr = g[g.rc]
        for var in ["dhigh", "dhigh60", "z1", "downrun", "sdratio"]:
            x = gr.dropna(subset=[var, "ex"])
            lo = x[x[var] <= x[var].median()]; hi = x[x[var] > x[var].median()]
            m1, t1, n1, G1 = clus_t(lo, "ex"); m2, t2, n2, G2 = clus_t(hi, "ex")
            rho, p = stats.spearmanr(x[var], x["ex"])
            res.append({"h": h, "var": var, "lo_mean": m1, "lo_t": t1, "lo_n": n1, "hi_mean": m2, "hi_t": t2,
                        "hi_n": n2, "rho": rho, "p": p})
        # dhigh by year
        if h == 10:
            x = gr.dropna(subset=["dhigh"]).copy()
            x["far"] = x["dhigh"] <= x["dhigh"].median()
            out["h10 short excess by far-from-high and year"] = x.groupby(["yr", "far"])["ex"].agg(["mean", "count"])
            out["h10 short excess by far-from-high and coin"] = x.groupby(["coin", "far"])["ex"].agg(["mean", "count"])
    out["halves: short excess clustered t"] = pd.DataFrame(res).round(4)

    # the idea's cases: large falls (z1 <= -2) in rc, rebound 0-2 days then 3-20 days, all such days
    allg = d[(d.pos % 20 == 0) & d["f20"].notna()]
    drift20 = allg.groupby("coin")["f20"].mean()
    drift2 = d[(d.pos % 2 == 0) & d["f2"].notna()].groupby("coin")["f2"].mean()
    ev = d[d.rc & (d.z1 <= -1.5)].dropna(subset=["f2", "f3_20"]).copy()
    ev["ex2"] = -(ev["f2"] - ev["coin"].map(drift2))
    ev["ex3_20"] = -(ev["f3_20"] - ev["coin"].map(drift20) * 18 / 20)
    s = {}
    for col in ["ex2", "ex3_20"]:
        m, t, n, G = clus_t(ev, col); s[col] = {"mean": m, "t": t, "n": n, "days": G}
    out["falls z<=-1.5 in rc: short excess 0-2d and 3-20d"] = pd.DataFrame(s).T
    return out
