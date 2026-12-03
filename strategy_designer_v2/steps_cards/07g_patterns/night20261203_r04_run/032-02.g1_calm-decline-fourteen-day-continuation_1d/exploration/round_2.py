def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    coinmean = {}
    for coin, ws in data["bars"].items():
        allg = []
        for w, b in ws.items():
            c = b.reset_index(drop=True)["close"].astype(float)
            allg.append((c.shift(-H) / c - 1).iloc[::H].dropna())
        coinmean[coin] = pd.concat(allg).mean()
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            d = pd.DataFrame({"coin": coin, "w": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "fwd3": c.shift(-H) / c - 1, "fwd1": c.shift(-1) / c - 1,
                "r1": c / c.shift(1) - 1,
                "rng": (hi - lo) / c,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "upup": (c > c.shift(1)).astype(float).rolling(5).sum(),
                "fc": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm"),
                "pos": np.arange(len(b))})
            d["rng20"] = d["rng"] / d["rng"].rolling(20).median()
            d["rngvol"] = d["rng"] / d["r1"].rolling(20).std()
            d["ex3"] = d["fwd3"] - coinmean[coin]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    def slope_t(G, f, y="ex3"):
        G = G.dropna(subset=[f, y])
        x = (G[f] - G[f].mean()) / G[f].std()
        X = np.column_stack([np.ones(len(G)), x.values]); Y = G[y].values
        beta = np.linalg.lstsq(X, Y, rcond=None)[0]; e = Y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, idx in G.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        V = XtXi @ meat @ XtXi
        return beta[1] * 100, beta[1] / np.sqrt(V[1, 1]), len(G)
    res = []
    for off in range(3):
        F = D[D["fc"] & (D["pos"] % H == off)]
        for f in ["rng", "rng20", "rngvol", "upup", "clv", "r1"]:
            s, t, n = slope_t(F, f)
            res.append([off, f, round(s, 3), round(t, 2), n])
    out["fc slope ex3 % per sd, day-clustered t, by grid offset"] = pd.DataFrame(res, columns=["off", "feat", "slope%", "t", "n"])
    Fall = D[D["fc"]].dropna(subset=["fwd3", "rng"])
    q = pd.qcut(Fall["rng"].rank(method="first"), 5, labels=False)
    out["fc all bars ex3% by rng quintile"] = Fall.groupby(q)["ex3"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100)
    out["fc rng q4 vs rest by coin ex3%"] = Fall.assign(top=(q == 4)).groupby(["coin", "top"])["ex3"].mean().unstack() * 100
    out["fc rng q4 vs rest by window ex3%"] = Fall.assign(top=(q == 4)).groupby(["w", "top"])["ex3"].mean().unstack() * 100
    # wide day split by close location
    Fw = Fall[q == 4]
    out["fc widest days by clv half ex3%"] = Fw.groupby(Fw["clv"] > 0.5)["ex3"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100)
    out["fc widest days by r1 sign ex3%"] = Fw.groupby(Fw["r1"] > 0)["ex3"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100)
    Fu = D[D["fc"]].dropna(subset=["fwd3", "upup"])
    out["fc all bars ex3% by upup"] = Fu.groupby("upup")["ex3"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100)
    O = D[~D["fc"] & (D["pos"] % H == 0)]
    s, t, n = slope_t(O, "rng"); out["other regimes rng slope, t, n"] = f"{s:.3f} {t:.2f} {n}"
    return out
