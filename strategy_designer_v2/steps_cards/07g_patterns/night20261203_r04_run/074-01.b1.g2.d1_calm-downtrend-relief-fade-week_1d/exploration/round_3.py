def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            usual = r.abs().rolling(30, min_periods=20).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r2u": (c / c.shift(2) - 1) / usual,
                "r3u": (c / c.shift(3) - 1) / usual,
                "r4u": (c / c.shift(4) - 1) / usual,
                "ret5": c.shift(-5) / c - 1,
                "ret3": c.shift(-3) / c - 1,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift5 = D[D.pos % 5 == 0]["ret5"].mean()
    out = {"drift5 all": round(float(drift5), 5)}
    def ols_cl(df, x, y):
        dd = df[[x, y, "day"]].dropna()
        X = dd[x] - dd[x].mean(); Y = dd[y] - dd[y].mean()
        b = (X * Y).sum() / (X * X).sum()
        e = Y - b * X
        s = (X * e).groupby(dd["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (X * X).sum()
        return b, b / se, len(dd), G
    res = []
    for reg in [("falling", "calm"), ("falling", "agitated"), ("rising", "calm"), ("choppy", "calm")]:
        sub = D[(D.tr == reg[0]) & (D.ag == reg[1])]
        for off in range(5):
            g = sub[sub.pos % 5 == off]
            for x in ["r3u"]:
                b, t, n, G = ols_cl(g, x, "ret5")
                res.append({"reg": reg[0] + " " + reg[1], "off": off, "x": x, "slope_bp": 1e4 * b, "t": t, "n": n, "days": G})
    out["slope ret5 on r3u, per grid offset"] = pd.DataFrame(res)
    fc = D[(D.tr == "falling") & (D.ag == "calm")].copy()
    for x in ["r2u", "r3u", "r4u"]:
        b, t, n, G = ols_cl(fc, x, "ret5")
        out[f"fc all bars slope ret5 on {x} (overlapping, day-clustered)"] = f"{1e4*b:.1f}bp t {t:.2f} n {n} days {G}"
    fc["neg"] = -fc["r3u"].clip(upper=0)
    g0 = fc[fc.pos % 5 == 0]
    b, t, n, G = ols_cl(g0[g0.r3u < 0], "neg", "ret5")
    out["fc grid, r3u<0 only: slope of ret5 on fall depth"] = f"{1e4*b:.1f}bp t {t:.2f} n {n}"
    fc["q"] = pd.qcut(fc["r3u"].rank(method="first"), 4, labels=False)
    low = fc[fc.q == 0]
    out["fc lowest r3u quartile, ret5 unusual (minus drift) by window, all bars"] = low.groupby("win")["ret5"].agg(
        n="count", mean_pct=lambda x: 100 * (x.mean() - drift5))
    out["fc lowest r3u quartile, by coin"] = low.groupby("coin")["ret5"].agg(n="count", mean_pct=lambda x: 100 * (x.mean() - drift5))
    out["fc lowest r3u quartile, by year"] = low.groupby("yr")["ret5"].agg(n="count", mean_pct=lambda x: 100 * (x.mean() - drift5))
    out["fc ret3 by r3u quartile, all bars"] = fc.groupby("q")["ret3"].agg(n="count", mean_pct=lambda x: 100 * x.mean())
    return out
