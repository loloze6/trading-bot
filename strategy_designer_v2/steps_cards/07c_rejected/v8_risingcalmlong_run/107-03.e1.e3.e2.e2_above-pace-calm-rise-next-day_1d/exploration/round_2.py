def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": w, "wn": int(w[1:]), "pos": np.arange(len(b)),
                "day": ts.dt.floor("D").astype("int64"),
                "year": ts.dt.year,
                "r20": c / c.shift(20) - 1,
                "vol20": r.rolling(20).std(),
                "er": (c / c.shift(20) - 1).abs() / r.abs().rolling(20).sum(),
                "up20": (r > 0).astype(float).where(r.notna()).rolling(20).mean(),
                "raw": pd.to_numeric(b.get("debug_info.components.excess_rise.last_history_value"), errors="coerce"),
                "inreg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
            })
            df["r20n"] = df["r20"] / (df["vol20"] * np.sqrt(20))
            for h in [1, 3, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    out = {}

    def clust_t(s, x, y="ex"):
        s = s.dropna(subset=[x, y])
        X = np.column_stack([np.ones(len(s)), s[x].values])
        yv = s[y].values
        XtX = np.linalg.inv(X.T @ X)
        beta = XtX @ X.T @ yv
        e = yv - X @ beta
        sc = pd.DataFrame(X * e[:, None]).groupby(s["day"].values).sum().values
        G = len(sc)
        V = XtX @ (sc.T @ sc) @ XtX * G / (G - 1) * (len(s) - 1) / (len(s) - 2)
        return beta[1], beta[1] / np.sqrt(V[1, 1]), len(s), G

    reg = []
    terc = []
    for h in [1, 3, 5, 10]:
        g = D[D["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        s = g[g["inreg"]].dropna(subset=["ex", "r20n"])
        for x in ["r20n", "er", "up20", "r20", "raw"]:
            b1, t, n, G = clust_t(s, x)
            reg.append({"h": h, "x": x, "slope": b1, "t_clust": t, "n": n, "days": G})
        s = s.copy()
        s["q"] = pd.qcut(s["r20n"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
        t = s.groupby("q", observed=True)["ex"].agg(["mean", "count"])
        t["mean"] *= 100
        t["h"] = h
        terc.append(t.reset_index())
        if h == 1:
            hs = s
    out["clustered_t_inregime"] = pd.DataFrame(reg)
    out["r20n_quartiles"] = pd.concat(terc)
    # split halves of windows, coins, years at h=1 for r20n
    hs = hs.copy()
    hs["half"] = np.where(hs["wn"] <= 12, "w1-w12", "w13-w18")
    out["h1_r20n_by_half"] = hs.groupby("half").apply(lambda x: pd.Series(dict(zip(["slope", "t", "n", "days"], clust_t(x, "r20n")))))
    out["h1_r20n_by_coin"] = hs.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "corr": x["ex"].corr(x["r20n"]), "mean_ex%": x["ex"].mean() * 100}))
    out["h1_r20n_by_year"] = hs.groupby("year").apply(lambda x: pd.Series({"n": len(x), "corr": x["ex"].corr(x["r20n"]), "mean_ex%": x["ex"].mean() * 100}))
    out["corr_features"] = hs[["r20n", "er", "up20", "r20", "raw"]].corr()
    return out
