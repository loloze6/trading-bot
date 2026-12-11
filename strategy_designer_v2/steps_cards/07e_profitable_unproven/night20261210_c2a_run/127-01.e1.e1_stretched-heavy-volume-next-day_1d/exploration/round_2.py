def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float); o = b["open"].astype(float)
            r = c.pct_change()
            sma = c.rolling(20).mean(); sd = r.rolling(20).std()
            df = pd.DataFrame({"coin": coin, "win": w, "pos_i": np.arange(len(b)),
                               "trend": b["regime_trend"], "vr": v / v.rolling(30).mean(),
                               "stretch": (c / sma - 1) / sd, "r1": r, "upday": c > o,
                               "ts": b["timestamp"].astype(str).str[:10]})
            for h in (1, 3, 5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    for h in (1, 3, 5, 10):
        d = A[A.pos_i % h == 0].groupby("coin")[f"f{h}"].mean()
        A[f"x{h}"] = A[f"f{h}"] - A.coin.map(d)
    R = A[(A.trend == "rising")].dropna(subset=["vr", "stretch"])
    def cl_t(g, col):
        s = g.groupby("ts")[col].sum(); n = g.groupby("ts")[col].size()
        m = g[col].mean(); dev = (g[col] - m).groupby(g.ts).sum()
        se = np.sqrt((dev ** 2).sum()) / len(g)
        return m / se, len(s)
    out = {}
    res = []
    for h in (1, 3, 5, 10):
        g = R[(R.pos_i % h == 0) & (R.stretch > 0)].dropna(subset=[f"x{h}"]).copy()
        g["q"] = pd.qcut(g.vr, 5, labels=False)
        for q, gg in g.groupby("q"):
            t, nd = cl_t(gg, f"x{h}")
            res.append({"h": h, "q": q, "n": len(gg), "days": nd, "vr": gg.vr.mean(), "mean_x": gg[f"x{h}"].mean(), "t_day": t})
        sl = np.polyfit(np.log(g.vr), g[f"x{h}"], 1)[0]
        res.append({"h": h, "q": "slope_logvr", "n": len(g), "mean_x": sl, "t_day": np.nan})
    out["above-mean rising: vol ratio quintile"] = pd.DataFrame(res)
    res = []
    for h in (1, 3, 5):
        g = R[(R.pos_i % h == 0) & (R.stretch <= 0)].dropna(subset=[f"x{h}"]).copy()
        g["q"] = pd.qcut(g.vr, 3, labels=False)
        for q, gg in g.groupby("q"):
            t, nd = cl_t(gg, f"x{h}")
            res.append({"h": h, "q": q, "n": len(gg), "vr": gg.vr.mean(), "mean_x": gg[f"x{h}"].mean(), "t_day": t})
    out["below-mean rising: vol ratio tercile"] = pd.DataFrame(res)
    # robustness of heavy&above at h=3 without w16 and without DOGE, by window
    g = R[(R.pos_i % 3 == 0) & (R.stretch > 0) & (R.vr > 1)].dropna(subset=["x3"])
    rob = {}
    for nm, gg in {"all": g, "no_w16": g[g.win != "w16"], "no_DOGE": g[g.coin != "DOGEUSD"],
                   "no_w16_no_DOGE": g[(g.win != "w16") & (g.coin != "DOGEUSD")]}.items():
        t, nd = cl_t(gg, "x3")
        rob[nm] = {"n": len(gg), "mean_x3": gg.x3.mean(), "t_day": t, "median_x3": gg.x3.median(), "share_pos": (gg.x3 > 0).mean()}
    out["heavy&above h3 robustness"] = pd.DataFrame(rob).T
    gw = g.groupby("win").agg(n=("x3", "size"), mean_x3=("x3", "mean"))
    out["heavy&above h3 by window"] = gw.reindex(sorted(gw.index, key=lambda s: int(s[1:])))
    out["heavy&above h3 by coin"] = g.groupby("coin").agg(n=("x3", "size"), mean_x3=("x3", "mean"))
    # same-day move: up day vs down day on heavy above
    res = []
    for h in (1, 3):
        g2 = R[(R.pos_i % h == 0) & (R.stretch > 0) & (R.vr > 1)].dropna(subset=[f"x{h}"])
        for u, gg in g2.groupby("upday"):
            t, nd = cl_t(gg, f"x{h}")
            res.append({"h": h, "upday": u, "n": len(gg), "mean_x": gg[f"x{h}"].mean(), "t_day": t})
    out["heavy&above by up/down day"] = pd.DataFrame(res)
    return out
