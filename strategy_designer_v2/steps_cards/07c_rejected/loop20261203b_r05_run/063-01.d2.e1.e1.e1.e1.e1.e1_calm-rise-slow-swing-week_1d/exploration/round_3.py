def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    drift = {}
    rows = []
    H = [5, 10, 20]
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r5 = c / c.shift(5) - 1
            sc5 = r5 / r5.abs().rolling(60, min_periods=30).mean()
            r20 = c / c.shift(20) - 1
            sc20 = r20 / r20.abs().rolling(120, min_periods=60).mean()
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            n = len(b)
            for i in range(n):
                if not rc.iloc[i]:
                    continue
                d = {"coin": coin, "pos": i, "sc5": sc5.iloc[i], "sc20": sc20.iloc[i],
                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year, "day": str(b["timestamp"].iloc[i])[:10]}
                for h in H:
                    d[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)] if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)

    def clslope(g, v, y):
        x = g[v] - g[v].mean(); yy = g[y]
        b1 = (x * yy).sum() / (x * x).sum()
        e = yy - yy.mean() - b1 * x
        s = (x * e).groupby(g["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (x * x).sum()
        return b1, b1 / se

    res = []
    for v in ["sc5", "sc20"]:
        for h in H:
            for side in ["all", "rise"]:
                for excl in ["none", "XRP"]:
                    g = df[df["pos"] % h == 0].dropna(subset=[f"f{h}", v])
                    if side == "rise":
                        g = g[g[v] > 0]
                    if excl == "XRP":
                        g = g[g["coin"] != "XRPUSD"]
                    if len(g) < 8:
                        continue
                    g = g.copy()
                    g["rk"] = g[v].rank(pct=True)
                    b1, t = clslope(g, v, f"f{h}")
                    b2, t2 = clslope(g, "rk", f"f{h}")
                    q = g[v] >= g[v].quantile(2/3); lo = g[v] <= g[v].quantile(1/3)
                    res.append({"var": v, "h": h, "side": side, "excl": excl, "n": len(g), "days": g["day"].nunique(),
                                "slope": b1, "t": t, "rank_slope": b2, "rank_t": t2,
                                "top3_minus_bot3": g.loc[q, f"f{h}"].mean() - g.loc[lo, f"f{h}"].mean()})
    out["slopes day-clustered"] = pd.DataFrame(res)
    g = df[df["pos"] % 10 == 0].dropna(subset=["f10", "sc20"])
    g = g.copy(); g["t3"] = pd.qcut(g["sc20"], 3, labels=False)
    out["sc20 terciles h10 by year"] = g.groupby(["year", "t3"])["f10"].mean().unstack()
    out["sc20 terciles h10 by coin"] = g.groupby(["coin", "t3"])["f10"].mean().unstack()
    return out
