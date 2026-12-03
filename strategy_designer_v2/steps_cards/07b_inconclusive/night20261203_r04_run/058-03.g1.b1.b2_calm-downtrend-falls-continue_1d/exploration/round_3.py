def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r5 = c / c.shift(5) - 1
            fc = b["forecast"].astype(float)
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            for h in [2, 3, 4, 5, 6]:
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(b), h):
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     fwd=fwd.iloc[i], r5=r5.iloc[i], fc=fc.iloc[i], reg=bool(reg.iloc[i])))
    d = pd.DataFrame(rows)
    d["mu"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["mu"]
    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, short_ex=np.nan))
        res = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=res.slope, t=res.slope / res.stderr, short_ex=-g["ex"].mean()))
    res = []
    for h in [2, 3, 4, 5, 6]:
        g = d[(d.reg) & (d.r5 < 0) & (d.h == h)]
        s1 = slope(g, "r5"); s2 = slope(g[g.fc < 0], "fc")
        res.append(dict(h=h, n_r5=s1["n"], t_r5=s1["t"], short_ex=s1["short_ex"], n_fc=s2["n"], t_fc=s2["t"]))
    out["falling calm by horizon: r5 and forecast slopes"] = pd.DataFrame(res).set_index("h")
    res = []
    for h in [3, 5]:
        g = d[(d.reg) & (d.r5 < 0) & (d.h == h)]
        for w in sorted(g.w.unique()):
            s = slope(g[g.w != w], "r5")
            res.append(dict(h=h, left_out=w, n=s["n"], t=s["t"]))
        s = slope(g[~g.year.isin([2018])], "r5"); res.append(dict(h=h, left_out="year2018", n=s["n"], t=s["t"]))
        s = slope(g[g.r5 > g.r5.quantile(0.1)], "r5"); res.append(dict(h=h, left_out="deepest10pct", n=s["n"], t=s["t"]))
    out["leave out"] = pd.DataFrame(res).set_index(["h", "left_out"])
    g = d[(d.reg) & (d.r5 < 0) & (d.h == 5)].copy()
    g["fq"] = pd.qcut(g["fc"].rank(method="first"), 4, labels=False)
    out["h5 forecast quartile (0 most short)"] = g.groupby("fq").agg(n=("ex", "size"), fc=("fc", "mean"), ex=("ex", "mean"))
    return out
