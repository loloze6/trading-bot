def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            n = len(b); low = b["low"].values; close = b["close"].values
            dsl = np.full(n, np.nan)
            for i in range(29, n):
                seg = low[i-29:i+1]
                dsl[i] = (len(seg)-1) - (len(seg)-1-np.argmin(seg[::-1]))
            for h in (1, 2, 3, 5):
                fr = np.full(n, np.nan); fr[:n-h] = close[h:]/close[:n-h]-1; b[f"f{h}"] = fr
            b["dsl"] = dsl; b["pos"] = np.arange(n); b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 3, 5):
        drift = df[df.pos % h == 0].groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = df[f"f{h}"] - df.coin.map(drift)
    reg = (df.regime_trend == "falling") & (df.regime_agitation == "agitated")
    d = df[reg & df.dsl.notna()].copy()
    out = {}
    def slope_t(g, col):
        g = g.dropna(subset=[col])
        if len(g) < 6: return (len(g), np.nan, np.nan)
        lr = stats.linregress(-g.dsl, g[col])
        return (len(g), lr.slope, lr.slope/lr.stderr)
    res = {}
    for h in (1, 2, 3, 5):
        g = d[d.pos % h == 0]
        res[f"h{h} all"] = slope_t(g, f"x{h}")
        res[f"h{h} no w17"] = slope_t(g[g.win != "w17"], f"x{h}")
        res[f"h{h} w17 only"] = slope_t(g[g.win == "w17"], f"x{h}")
    out["slope n, slope, t"] = pd.DataFrame(res, index=["n", "slope", "t"]).T.round(4)
    g = d[d.pos % 5 == 0].dropna(subset=["x5"])
    out["h5 by year"] = g.groupby("year").apply(lambda q: pd.Series(slope_t(q, "x5"), index=["n", "slope", "t"])).round(4)
    out["h5 cases per window"] = g.groupby("win").size()
    g1 = d.dropna(subset=["x1"])
    out["h1 by coin"] = g1.groupby("coin").apply(lambda q: pd.Series(slope_t(q, "x1"), index=["n", "slope", "t"])).round(4)
    # day-clustered style: pool per day mean
    gd = g1.groupby("day").agg(x=("x1", "mean"), dsl=("dsl", "mean"))
    lr = stats.linregress(-gd.dsl, gd.x)
    out["h1 day-pooled t (days)"] = f"t={lr.slope/lr.stderr:.3f}, days={len(gd)}"
    out["share of regime bars in w17"] = float((d.win == "w17").mean())
    return out
