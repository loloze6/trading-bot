def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            lr = np.log(c).diff()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            f["ra"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            f["year"] = pd.to_datetime(b["timestamp"]).dt.year.values
            f["rv20"] = lr.rolling(20).std()
            for k in (3, 5, 10):
                f[f"r{k}p"] = c / c.shift(k) - 1
                f[f"z{k}"] = np.log(c / c.shift(k)) / (f["rv20"] * np.sqrt(k))
            f["vg"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            f["clv"] = (c - b["low"]) / rng
            for h in (3, 5, 10, 20):
                f[f"fr{h}"] = c.shift(-h) / c - 1
            f["alloc"] = b["postRebalance_current_allocation"].values
            f["fc"] = b["forecast"].values
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    def clus_t(s, ex, day):
        d = pd.DataFrame({"x": s, "day": day}).groupby("day")["x"].sum()
        m = s.mean(); n = len(s)
        dev = (s - m)
        dd = pd.DataFrame({"x": dev, "day": day}).groupby("day")["x"].sum()
        se = np.sqrt((dd**2).sum()) / n
        return m / se if se > 0 else np.nan, len(dd)
    res = []
    for h in (3, 5, 10, 20):
        g = A[(A["pos"] % h == 0) & A[f"fr{h}"].notna()].copy()
        drift = g.groupby("coin")[f"fr{h}"].mean()
        usual = g.groupby("coin")[f"fr{h}"].std()
        g["ex"] = g[f"fr{h}"] - g["coin"].map(drift)
        gr = g[g["ra"]]
        for ft in ("r3p","r5p","r10p","z3","z5","z10","clv","rv20"):
            s = gr[[ft, "ex", "day", "coin", "win"]].dropna()
            if len(s) < 20: continue
            rho, p = stats.spearmanr(s[ft], s["ex"])
            # short side: weakest third, short-direction excess
            q = s[ft].rank(pct=True)
            lo = s[q <= 1/3]
            t, nd = clus_t(-lo["ex"], None, lo["day"])
            res.append({"h": h, "feat": ft, "n": len(s), "rho": round(rho,3), "p": round(p,4),
                        "lowT_short_ex": round(-lo["ex"].mean(),4), "t_clus": round(t,2), "days": nd,
                        "lowT_total_short": round(-lo[f"fr{h}"].mean(),4)})
    out["RA short side by recent weakness"] = pd.DataFrame(res)
    # robustness of r5p at h5: by year, coin, window halves
    h = 5
    g = A[(A["pos"] % h == 0) & A["fr5"].notna()].copy()
    g["ex"] = g["fr5"] - g["coin"].map(g.groupby("coin")["fr5"].mean())
    gr = g[g["ra"]].dropna(subset=["r5p"]).copy()
    gr["terc"] = pd.qcut(gr["r5p"].rank(method="first"), 3, labels=["low","mid","high"])
    out["h5 r5p terciles by year"] = gr.groupby(["year","terc"])["ex"].mean().unstack()
    out["h5 r5p terciles by coin"] = gr.groupby(["coin","terc"])["ex"].mean().unstack()
    out["h5 r5p tercile bounds"] = gr.groupby("terc")["r5p"].agg(["min","max","count"])
    # quintile grading
    gr["quint"] = pd.qcut(gr["r5p"].rank(method="first"), 5, labels=False)
    out["h5 r5p quintiles"] = gr.groupby("quint")["ex"].agg(["count","mean"])
    # all-offset check (overlap avoided per offset): mean rho across 5 grid offsets
    rhos = []
    for off in range(5):
        gg = A[((A["pos"] - off) % 5 == 0) & (A["pos"] >= off) & A["fr5"].notna() & A["ra"]].dropna(subset=["r5p"]).copy()
        gg["ex"] = gg["fr5"] - gg["coin"].map(g.groupby("coin")["fr5"].mean())
        r, p = stats.spearmanr(gg["r5p"], gg["ex"])
        rhos.append({"offset": off, "n": len(gg), "rho": round(r,3), "p": round(p,4)})
    out["h5 r5p rho by grid offset"] = pd.DataFrame(rhos)
    # book: positions vs trailing return
    ra = A[A["ra"]]
    out["RA bars: share short, mean alloc"] = f"{(ra['alloc']<0).mean():.3f} {ra['alloc'].mean():.3f}"
    return out
