def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    frames = []
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in (5, 10)}
        fs = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; rng = (b["high"] - b["low"]) / c
            b["rr"] = rng / rng.shift(1).rolling(20).mean()
            b["rr5"] = rng.rolling(5).mean() / rng.shift(5).rolling(20).mean()
            b["ret1"] = c.pct_change()
            b["clv"] = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            for h in (5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
                allr[h] += list(b.iloc[::h][f"f{h}"].dropna())
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            fs.append(b)
        for b in fs:
            for h in (5, 10):
                b[f"x{h}"] = b[f"f{h}"] - np.mean(allr[h]); b[f"u{h}"] = np.std(allr[h])
            frames.append(b)
    df = pd.concat(frames, ignore_index=True)
    df["day"] = pd.to_datetime(df["timestamp"]).dt.floor("D")
    cc = df[(df.regime_trend == "choppy") & (df.regime_agitation == "calm")].copy()
    def summ(s, h):
        s = s.dropna(subset=[f"x{h}"])
        if len(s) < 3: return pd.Series({"n": len(s)})
        m = s[f"x{h}"].mean()
        dev = (s[f"x{h}"] - m).groupby(s["day"]).sum()
        se = np.sqrt((dev**2).sum()) / len(s)
        return pd.Series({"n": len(s), "days": s["day"].nunique(), "mean%": 100*m, "t": m/se,
                          "str": (s[f"x{h}"]/s[f"u{h}"]).mean()})
    def slope(s, f, h):
        s = s.dropna(subset=[f, f"x{h}"])
        lr = stats.linregress(np.log(s[f]), s[f"x{h}"])
        r, p = stats.spearmanr(s[f], s[f"x{h}"])
        return pd.Series({"n": len(s), "slope_per_logrr%": 100*lr.slope, "t_slope": lr.slope/lr.stderr, "rho": r, "p": p})
    res = {}
    for h in (5, 10):
        g = cc[cc["pos"] % h == 0]
        res[f"h{h} all"] = slope(g, "rr", h)
        res[f"h{h} down"] = slope(g[g.ret1 < 0], "rr", h)
        res[f"h{h} up"] = slope(g[g.ret1 > 0], "rr", h)
        res[f"h{h} rr5 all"] = slope(g, "rr5", h)
        res[f"h{h} all no w18"] = slope(g[g.win != "w18"], "rr", h)
        # offset grids (robustness, info only)
        for o in range(1, h):
            g2 = cc[cc["pos"] % h == o]
            res[f"h{h} all off{o}"] = slope(g2, "rr", h)
    out["rr slopes"] = pd.DataFrame(res).T
    g = cc[cc["pos"] % 5 == 0].dropna(subset=["rr", "x5"])
    q = pd.qcut(g["rr"], 4, labels=False)
    out["rr quartiles h5"] = g.groupby(q).apply(lambda s: pd.concat([summ(s, 5), pd.Series({"rr_med": s.rr.median()})]))
    g10 = cc[cc["pos"] % 10 == 0].dropna(subset=["rr", "x10"])
    q = pd.qcut(g10["rr"], 3, labels=False)
    out["rr terciles h10"] = g10.groupby(q).apply(lambda s: pd.concat([summ(s, 10), pd.Series({"rr_med": s.rr.median()})]))
    # by coin & window: sign of rank corr
    out["rr rho by coin h5"] = g.groupby("coin").apply(lambda s: pd.Series({"n": len(s), "rho": stats.spearmanr(s.rr, s.x5)[0]}))
    gw = cc[cc["pos"] % 5 == 0].dropna(subset=["rr", "x5"])
    gw["yr"] = pd.to_datetime(gw["timestamp"]).dt.year
    out["rr rho by year h5"] = gw.groupby("yr").apply(lambda s: pd.Series({"n": len(s), "rho": stats.spearmanr(s.rr, s.x5)[0] if len(s) > 4 else np.nan}))
    # all regimes for contrast
    ga = df[df["pos"] % 5 == 0]
    ga["rg"] = ga.regime_trend + " " + ga.regime_agitation
    out["rr slope by regime h5"] = ga.groupby("rg").apply(lambda s: slope(s, "rr", 5) if s[["rr","x5"]].dropna().shape[0] > 20 else pd.Series({"n": len(s)}))
    # the book's case days: wide down vs wide up
    out["wide (rr>1) h5 by sign"] = g[g.rr > 1].groupby(np.sign(g[g.rr > 1].ret1)).apply(lambda s: summ(s, 5))
    return out
