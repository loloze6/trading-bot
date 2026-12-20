def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allr.append(c.pct_change().dropna())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            n = len(b)
            d = pd.DataFrame({"coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"])})
            d["wnum"] = int(w[1:])
            d["pos_in_win"] = np.arange(n)
            d["r"] = r
            for h in (1, 3, 5):
                d[f"ex{h}"] = c.shift(-h) / c - 1 - ((1 + mu) ** h - 1)
            s20 = r.rolling(20, min_periods=10).std()
            d["z"] = r / s20
            d["z5"] = (c / c.shift(5) - 1) / (s20 * np.sqrt(5))
            rng = (b["high"] - b["low"]).astype(float)
            d["clv"] = ((c - b["low"]) / rng).where(rng > 0)
            d["trend"] = b["regime_trend"].values
            d["agit"] = b["regime_agitation"].values
            rows.append(d)
    D = pd.concat(rows)
    D["day"] = D["ts"].dt.floor("D")
    D["half"] = np.where(D["wnum"] <= 9, "w1-9", "w10-18")

    def stat(g, col="ex1"):
        g = g.dropna(subset=[col])
        dm = g.groupby("day")[col].mean()
        n = len(dm)
        t = dm.mean() / (dm.std() / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"mean_%": 100 * g[col].mean(), "t_day": t, "n": len(g), "days": n})

    def slope_t(g, x, col="ex1"):
        g = g.dropna(subset=[x, col])
        if len(g) < 30:
            return pd.Series({"slope": np.nan, "t": np.nan, "n": len(g)})
        X = g[x].values; Y = g[col].values
        Xc = X - X.mean()
        b = (Xc * (Y - Y.mean())).sum() / (Xc ** 2).sum()
        res = Y - Y.mean() - b * Xc
        # cluster by day
        gg = pd.DataFrame({"day": g["day"].values, "s": Xc * res})
        sd = gg.groupby("day")["s"].sum()
        se = np.sqrt((sd ** 2).sum()) / (Xc ** 2).sum()
        return pd.Series({"slope_%": 100 * b, "t": b / se, "n": len(g)})

    out = {}
    # A: choppy, fall depth graded (down days only), by agit and half
    Dd = D[(D.r < 0)].copy()
    Dd["fall"] = -Dd["z"]
    out["choppy_down_slope_by_agit"] = Dd[Dd.trend == "choppy"].groupby("agit").apply(lambda g: slope_t(g, "fall"))
    out["choppy_down_slope_by_half"] = Dd[Dd.trend == "choppy"].groupby("half").apply(lambda g: slope_t(g, "fall"))
    out["rising_down_slope_by_agit"] = Dd[Dd.trend == "rising"].groupby("agit").apply(lambda g: slope_t(g, "fall"))
    # B: rising, 5-day fall graded, non-overlapping grids h=1,3,5
    res = []
    for h in (1, 3, 5):
        G = D[(D.pos_in_win % h == 0)].copy()
        G = G[G.z5 < 0]
        G["f5"] = -G["z5"]
        for tr in ("rising", "choppy", "falling"):
            for ag in ("agitated", "calm"):
                s = slope_t(G[(G.trend == tr) & (G.agit == ag)], "f5", f"ex{h}")
                res.append(pd.Series({"h": h, "trend": tr, "agit": ag, **s.to_dict()}))
    out["fall5_slope"] = pd.DataFrame(res)
    G = D[D.trend == "rising"].copy()
    G["z5q"] = pd.cut(G["z5"], [-np.inf, -1.5, -0.5, np.inf])
    out["rising_z5_by_half"] = G[G.z5 < -1.5].groupby("half").apply(stat)
    # C: choppy close near high fade
    C = D[D.trend == "choppy"].dropna(subset=["clv"]).copy()
    C["clvq"] = pd.cut(C["clv"], [0, 0.2, 0.4, 0.6, 0.8, 1.0001], include_lowest=True)
    out["choppy_clv_by_agit"] = C.groupby(["agit", "clvq"]).apply(stat)
    out["choppy_clv_slope_by_half"] = C.groupby("half").apply(lambda g: slope_t(g, "clv"))
    out["all_clv_slope_by_trend"] = D.dropna(subset=["clv"]).groupby("trend").apply(lambda g: slope_t(g, "clv"))
    out["choppy_clv_hi_3d"] = C[(C.clv > 0.8) & (C.pos_in_win % 3 == 0)].groupby("agit").apply(lambda g: stat(g, "ex3"))
    return out
