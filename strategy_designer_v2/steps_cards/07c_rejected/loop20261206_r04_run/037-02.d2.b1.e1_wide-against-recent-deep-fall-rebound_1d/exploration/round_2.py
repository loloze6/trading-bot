def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, ws in data["bars"].items():
        drift = {}
        for h in (1, 2, 3, 5):
            vals = []
            for w, b in ws.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(vals)
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]
            r1 = c / c.shift(1) - 1
            rng = (hi - lo) / c.shift(1)
            mr = rng.shift(1).rolling(20, min_periods=20).mean()
            sd20 = r1.shift(1).rolling(20, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r1": r1, "mult": rng / mr, "zfall": -r1 / sd20,
                "loc": (c - lo) / (hi - lo), "r3past": c / c.shift(3) - 1,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "fc": b["forecast"],
            })
            for h in (1, 2, 3, 5):
                d[f"f{h}"] = c.shift(-h) / c - 1 - drift[h]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True).dropna(subset=["r1", "mult", "zfall"])
    def slope_t(g, x, y):
        g = g.dropna(subset=[x, y])
        if len(g) < 20: return (len(g), np.nan, np.nan)
        X = g[x] - g[x].mean(); Y = g[y]
        b = (X * Y).sum() / (X * X).sum()
        res = Y - Y.mean() - b * X
        s = (X * res).groupby(g["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (X * X).sum()
        return (len(g), b, b / se)
    out = {}
    fa = D[D.fa]
    dn = fa[fa.r1 < 0].copy()
    dn["fallpct"] = -dn.r1 * 100
    dn["prod"] = dn.fallpct * dn.mult
    dn["lowclose"] = 1 - dn["loc"]
    dn["drop3"] = -dn.r3past
    res = []
    for h in (1, 2, 3, 5):
        g = dn[dn.pos % h == 0]
        for x in ("fallpct", "zfall", "mult", "prod", "lowclose", "drop3", "fc"):
            n, b, t = slope_t(g, x, f"f{h}")
            res.append({"h": h, "x": x, "n": n, "slope": b, "t": t})
    out["FA_down_slopes"] = pd.DataFrame(res).round(4)
    # all FA days (up and down): next return on past 1-day return and on 3-day return
    res = []
    for h in (1, 3, 5):
        g = fa[fa.pos % h == 0].copy()
        g["neg_r1"] = -g.r1; g["neg_r3"] = -g.r3past
        for x in ("neg_r1", "neg_r3"):
            n, b, t = slope_t(g, x, f"f{h}")
            res.append({"h": h, "x": x, "n": n, "slope": b, "t": t})
    out["FA_all_slopes"] = pd.DataFrame(res).round(4)
    # by zfall tercile, mean at horizons (grid)
    out2 = []
    for h in (1, 3, 5):
        g = dn[dn.pos % h == 0].copy()
        g["zq"] = pd.qcut(g.zfall, 3, labels=["small", "mid", "large"])
        for q, gg in g.groupby("zq", observed=True):
            x = gg[f"f{h}"].dropna()
            dm = gg.dropna(subset=[f"f{h}"]).groupby("day")[f"f{h}"].sum()
            t = dm.mean() / (dm.std(ddof=1) / np.sqrt(len(dm)))
            out2.append({"h": h, "zq": q, "n": len(x), "mean%": 100 * x.mean(), "t_day": t, "hit": (x > 0).mean()})
    out["FA_down_zfall_terciles"] = pd.DataFrame(out2).round(3)
    # by coin slope fallpct h1 and h3
    res = []
    for coin, g in dn.groupby("coin"):
        for h in (1, 3):
            gg = g[g.pos % h == 0]
            n, b, t = slope_t(gg, "zfall", f"f{h}")
            res.append({"coin": coin, "h": h, "n": n, "slope": b, "t": t})
    out["FA_down_zfall_by_coin"] = pd.DataFrame(res).round(4)
    return out
