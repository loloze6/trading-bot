def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    recs = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(60, min_periods=20).std()
            rng = (b["high"] - b["low"]).astype(float)
            df = pd.DataFrame({
                "coin": coin, "win": w, "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "pos": np.arange(len(b)),
                "r1": r1, "z1": r1 / sd.shift(1),
                "clv": (c - b["low"]) / rng.replace(0, np.nan),
                "vol_rel": b["volume"] / b["volume"].rolling(20).mean(),
                "dd30": c / c.rolling(30).max() - 1,
                "r20": c / c.shift(20) - 1,
                "f1": c.shift(-1) / c - 1, "f2": c.shift(-2) / c - 1, "f3": c.shift(-3) / c - 1, "f5": c.shift(-5) / c - 1,
                "reg": (b.regime_trend == "choppy") & (b.regime_agitation == "agitated")})
            recs.append(df)
    a = pd.concat(recs, ignore_index=True)
    # drifts per coin per horizon over all windows, non-overlapping grid
    for h in [1, 2, 3, 5]:
        g = a[a.pos % h == 0]
        dr = g.groupby("coin")[f"f{h}"].mean()
        a[f"x{h}"] = a[f"f{h}"] - a.coin.map(dr)
    def dayt(s, col):
        s = s.dropna(subset=[col])
        if len(s) < 3: return np.nan
        ds = s[col].groupby(s.day).sum()
        return s[col].mean() / (np.sqrt((ds ** 2).sum()) / len(s))
    r = a[a.reg].dropna(subset=["z1"])
    r = r.copy()
    r["zq"] = pd.qcut(r.z1, 5, labels=False)
    tab = []
    for h in [1, 2, 3, 5]:
        g = r[r.pos % h == 0]
        for q in range(5):
            s = g[g.zq == q]
            tab.append({"h": h, "q": q, "mean": s[f"x{h}"].mean(), "n": s[f"x{h}"].notna().sum(),
                        "days": s.dropna(subset=[f"x{h}"]).day.nunique(), "dayt": dayt(s, f"x{h}")})
    out["excess fwd by z(today's return) quintile, grid per h"] = pd.DataFrame(tab)
    low = r[r.zq == 0]
    out["q0 1d excess by window"] = low.groupby("win").x1.agg(["mean", "count"])
    out["q0 1d excess by coin"] = low.groupby("coin").x1.agg(["mean", "count"])
    out["q0 1d excess by year"] = low.groupby(low.day.dt.year).x1.agg(["mean", "count"])
    neg = r[r.r1 < 0].dropna(subset=["x1"])
    rho = stats.spearmanr(-neg.z1, neg.x1)
    out["down days: spearman(-z1, next-day excess)"] = pd.Series({"rho": rho[0], "p": rho[1], "n": len(neg)})
    # within lowest quintile, does low close or high volume matter
    l2 = low.dropna(subset=["clv", "x1"])
    out["q0 split by clv half"] = l2.groupby(l2.clv > l2.clv.median()).x1.agg(["mean", "count"])
    l3 = low.dropna(subset=["vol_rel", "x1"])
    out["q0 split by vol_rel half"] = l3.groupby(l3.vol_rel > l3.vol_rel.median()).x1.agg(["mean", "count"])
    l4 = low.dropna(subset=["dd30", "x1"])
    out["q0 split by dd30 half (True = nearer high)"] = l4.groupby(l4.dd30 > l4.dd30.median()).x1.agg(["mean", "count"])
    # outside regime, same quintile edges, for contrast
    o = a[~a.reg].dropna(subset=["z1", "x1"])
    edges = r.z1.quantile([0.2]).iloc[0]
    out["outside regime: z1 below regime q0 edge, next-day excess"] = pd.Series({
        "mean": o[o.z1 < edges].x1.mean(), "n": (o.z1 < edges).sum(), "dayt": dayt(o[o.z1 < edges], "x1")})
    # dd30 on 5-day grid with day-t
    g5 = r[(r.pos % 5 == 0)].dropna(subset=["dd30", "x5"])
    g5q = pd.qcut(g5.dd30.rank(method="first"), 4, labels=False)
    out["dd30 quartiles, 5d excess, day-t"] = pd.DataFrame({"mean": g5.groupby(g5q).x5.mean(), "n": g5.groupby(g5q).x5.count(),
        "dayt": g5.groupby(g5q).apply(lambda s: dayt(s, "x5"))})
    return out
