def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 2, 3, 5]
    coinmean = {}
    for c, ws in bars.items():
        for h in H:
            rr = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rr.extend(cl[idx + h] / cl[idx] - 1)
            coinmean[(c, h)] = np.mean(rr) if rr else np.nan
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"]; r = cl.pct_change()
            vol = r.rolling(30).std()
            low3 = cl.shift(1).rolling(3).min()
            push = (cl - low3) / low3 / vol
            ret3 = (cl / cl.shift(3) - 1) / vol
            ret1 = r / vol
            rng = (b["high"] - b["low"])
            clpos = (cl - b["low"]) / rng.replace(0, np.nan)
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for i in range(n):
                if not ra.iloc[i] or not np.isfinite(push.iloc[i]):
                    continue
                d = {"coin": c, "i": i, "push": push.iloc[i], "ret3": ret3.iloc[i], "ret1": ret1.iloc[i],
                     "clpos": clpos.iloc[i], "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                for h in H:
                    d[f"ex{h}"] = (cl.iloc[i + h] / cl.iloc[i] - 1 - coinmean[(c, h)]) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    def summ(g, col):
        g = g.dropna(subset=[col])
        if len(g) < 3:
            return pd.Series({"n": len(g), "mean%": np.nan, "t": np.nan, "days": np.nan})
        m = g[col].mean()
        se = np.sqrt(((g[col] - m).groupby(g["day"]).sum() ** 2).sum()) / len(g)
        return pd.Series({"n": len(g), "mean%": 100 * m, "t": m / se if se > 0 else np.nan, "days": g["day"].nunique()})
    out = {}
    g3 = df[df.i % 3 == 0].dropna(subset=["ex3"])
    def slope_t(g, x, y):
        g = g.dropna(subset=[x, y])
        if len(g) < 5: return np.nan
        s = stats.linregress(g[x], g[y]); return s.slope / s.stderr
    out["slope t ex3 on push, push<=3 (grid)"] = slope_t(g3[g3.push <= 3], "push", "ex3")
    out["slope t ex3 on push, push in (0,3] (grid)"] = slope_t(g3[(g3.push > 0) & (g3.push <= 3)], "push", "ex3")
    out["slope t ex3 on ret3 (grid)"] = slope_t(g3, "ret3", "ex3")
    out["slope t ex3 on ret1 (grid)"] = slope_t(g3, "ret1", "ex3")
    df["pb"] = pd.cut(df.push, [-np.inf, 0, 1, 2, 3, np.inf])
    tab = {}
    for h in H:
        gh = df[df.i % h == 0]
        tab[h] = gh.groupby("pb", observed=True).apply(lambda g: summ(g, f"ex{h}"))["t"]
    out["t by push bucket x horizon"] = pd.DataFrame(tab)
    a = g3[g3.push >= 2].copy()
    a["cp"] = pd.cut(a.clpos, [-0.01, 0.5, 0.8, 1.01])
    out["push>=2 3d by close position in day range"] = a.groupby("cp", observed=True).apply(lambda g: summ(g, "ex3"))
    g3b = g3.copy()
    g3b["big"] = g3b.push >= 2
    out["by coin x (push>=2) 3d"] = g3b.groupby(["coin", "big"]).apply(lambda g: summ(g, "ex3"))
    return out
