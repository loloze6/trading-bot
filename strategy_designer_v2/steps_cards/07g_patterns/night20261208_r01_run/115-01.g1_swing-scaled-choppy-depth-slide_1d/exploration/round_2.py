def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            hi30 = c.rolling(30, min_periods=30).max()
            sd30 = r1.rolling(30, min_periods=20).std()
            dpct = (c - hi30) / hi30
            depth = dpct / sd30
            df = pd.DataFrame({"coin": coin, "w": w, "wn": int(w[1:]), "pos": np.arange(len(b)),
                               "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                               "depth": depth, "dpct": dpct, "fc": b["forecast"].astype(float),
                               "alloc": b["postRebalance_current_allocation"].astype(float),
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for h in (3, 5, 10, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["g1"] = c.shift(-1) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    def ctstat(g, col):
        g = g.dropna(subset=[col])
        n = len(g)
        if n < 5: return pd.Series({"n": n, "mean_%": np.nan, "t_day": np.nan, "days": np.nan})
        m = g[col].mean()
        dev = (g[col] - m).groupby(g["day"]).sum()
        G = len(dev)
        se = np.sqrt(G / (G - 1) * (dev ** 2).sum()) / n if G > 1 else np.nan
        return pd.Series({"n": n, "mean_%": 100 * m, "t_day": m / se if se else np.nan, "days": G})
    res = {}
    for h in (3, 5, 10, 20):
        G = A[A.pos % h == 0].dropna(subset=[f"f{h}", "depth"]).copy()
        drift = G.groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift)
        cuts = G["depth"].quantile([0.2, 0.4]).values
        G["deep"] = np.where(G["depth"] <= cuts[0], "deepest", np.where(G["depth"] <= cuts[1], "q2", "rest"))
        for tr in ("choppy", "rising", "falling"):
            for dq in ("deepest", "q2", "rest"):
                s = ctstat(G[(G.trend == tr) & (G.deep == dq)], "ex")
                res[(h, tr, dq)] = s
    out["excess by horizon x trend x depth (day-clustered t)"] = pd.DataFrame(res).T
    G = A[A.pos % 10 == 0].dropna(subset=["f10", "depth"]).copy()
    drift = G.groupby("coin")["f10"].mean()
    G["ex"] = G["f10"] - G["coin"].map(drift)
    cut = G["depth"].quantile(0.4)
    D = G[(G.depth <= cut) & (G.trend.isin(["choppy", "rising"]))]
    out["deep 2 quintiles, 10d ex, by trend x window half"] = D.groupby(["trend", np.where(D.wn <= 9, "w1-9", "w10-18")])["ex"].agg(["count", lambda s: 100 * s.mean()])
    out["deep 2 quintiles, 10d ex, by trend x coin"] = D.groupby(["trend", "coin"])["ex"].agg(["count", lambda s: 100 * s.mean()])
    # graded within choppy: depth decile correlation, raw pct vs swing-scaled
    C = G[G.trend == "choppy"]
    R = G[G.trend == "rising"]
    out["spearman depth vs ex"] = pd.Series({"choppy swing-scaled": C[["depth", "ex"]].corr("spearman").iloc[0, 1],
                                             "choppy pct": C[["dpct", "ex"]].corr("spearman").iloc[0, 1],
                                             "rising swing-scaled": R[["depth", "ex"]].corr("spearman").iloc[0, 1],
                                             "rising pct": R[["dpct", "ex"]].corr("spearman").iloc[0, 1],
                                             "n choppy": len(C), "n rising": len(R)})
    # book: forecast vs raw depth; position-day gain by depth
    Ch = A[(A.trend == "choppy")].dropna(subset=["depth", "g1"])
    Ch = Ch.assign(dq=pd.qcut(Ch["depth"], 5, labels=["deepest", "q2", "q3", "q4", "near"]))
    out["choppy bars: by raw depth quintile, share short, mean forecast, pos gain bps"] = Ch.groupby("dq", observed=True).apply(
        lambda g: pd.Series({"bars": len(g), "share_short": (g.alloc < 0).mean(), "mean_fc": g.fc.mean(),
                             "pos_gain_bps": 1e4 * (g.alloc * g.g1).mean(), "next1d_bps": 1e4 * g.g1.mean()}))
    out["corr forecast vs raw depth (choppy)"] = Ch[["fc", "depth"]].corr("spearman").iloc[0, 1]
    return out
