def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        mu = pd.concat([b["close"].pct_change() for b in wins.values()]).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            z = r / r.rolling(30).std().shift(1)
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "z": z, "r": r, "fa": fa, "fc": b["forecast"]})
            for h in [1, 2, 3, 5]:
                d[f"f{h}"] = c.shift(-h) / c - 1 - h * mu
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)

    def clus(g, x, y):
        g = g[g[x].notna() & g[y].notna()]
        n = len(g)
        if n < 8 or g[x].std() == 0:
            return pd.Series({"n": n})
        X = np.column_stack([np.ones(n), g[x].values]); Y = g[y].values
        XtX = np.linalg.inv(X.T @ X); b = XtX @ X.T @ Y; e = Y - X @ b
        sc = pd.DataFrame(X * e[:, None]).groupby(g["day"].values).sum().values
        G = len(sc); V = XtX @ (sc.T @ sc) @ XtX * G / max(G - 1, 1)
        m = Y.mean()
        sm = pd.Series(Y).groupby(g["day"].values).sum()
        return pd.Series({"n": n, "days": G, "mean_%": m * 100,
                          "slope_bps": b[1] * 1e4, "slope_t": b[1] / np.sqrt(V[1, 1]),
                          "mean_t_day": m * n / (sm.std() * np.sqrt(G)) if G > 1 else np.nan})
    out = {}
    S = D[D.fa & (D.fc > 0)].copy()
    out["n_forecast_pos_cases"] = len(S)
    out["fc_slope_by_h"] = pd.DataFrame({h: clus(S, "fc", f"f{h}") for h in [1, 2, 3, 5]}).T
    S2 = D[D.fa & (D.r < 0) & D.z.notna()].copy(); S2["fall"] = -S2.z
    out["z_slope_by_h_clustered"] = pd.DataFrame({h: clus(S2, "fall", f"f{h}") for h in [1, 2, 3, 5]}).T
    # non-overlapping 3-day grid: positions 0,3,6,... per window
    G3 = S2[S2.pos % 3 == 0]
    out["grid3_f3"] = clus(G3, "fall", "f3").to_frame().T
    G2 = S2[S2.pos % 2 == 0]
    out["grid2_f2"] = clus(G2, "fall", "f2").to_frame().T
    out["f3_by_window"] = S2.groupby("win").apply(lambda g: clus(g, "fall", "f3"))
    out["f3_by_coin"] = S2.groupby("coin").apply(lambda g: clus(g, "fall", "f3"))
    out["f3_by_year"] = S2.groupby("year").apply(lambda g: clus(g, "fall", "f3"))
    S2["half"] = pd.qcut(S2.fall, 2, labels=["small", "large"])
    out["f3_by_half"] = S2.groupby("half").apply(lambda g: clus(g, "fall", "f3"))
    # all FA days (rises incl.) for 3-day: does fall predict beyond rises?
    A = D[D.fa & D.z.notna()].copy(); A["negz"] = -A.z
    out["allFA_negz_f3"] = clus(A, "negz", "f3").to_frame().T
    return out
