def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in (1, 3, 5, 10):
                b[f"r{h}"] = b["close"].shift(-h) / b["close"] - 1
            up = (b["close"] > b["close"].shift(1)).astype(float)
            dn = (b["close"] < b["close"].shift(1)).astype(float)
            for L in (5, 10, 20):
                vu = (b["volume"] * up).rolling(L).sum() / up.rolling(L).sum()
                vd = (b["volume"] * dn).rolling(L).sum() / dn.rolling(L).sum()
                b[f"lr{L}"] = np.log(vu / vd).replace([np.inf, -np.inf], np.nan)
                b[f"z{L}"] = (b[f"lr{L}"] - b[f"lr{L}"].rolling(60, min_periods=20).mean()) / b[f"lr{L}"].rolling(60, min_periods=20).std()
            b["p10"] = b["close"] / b["close"].shift(10) - 1
            b["p20"] = b["close"] / b["close"].shift(20) - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    for h in (1, 3, 5, 10):
        B[f"mu{h}"] = B["coin"].map(B[B["pos"] % h == 0].groupby("coin")[f"r{h}"].mean())
        B[f"ex{h}"] = B[f"r{h}"] - B[f"mu{h}"]

    def clustered(G, y, xs):
        G = G.dropna(subset=[y] + xs)
        X = np.column_stack([np.ones(len(G))] + [G[x].values for x in xs])
        Y = G[y].values
        beta, *_ = np.linalg.lstsq(X, Y, rcond=None)
        e = Y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = pd.DataFrame(X * e[:, None]).groupby(G["day"].values).sum().values
        g = S.shape[0]
        V = XtXi @ (S.T @ S) @ XtXi * g / (g - 1)
        t = beta / np.sqrt(np.diag(V))
        return beta, t, len(G), g

    res = []
    R = B[B.inreg]
    for h in (1, 3, 5, 10):
        G = R[R.pos % h == 0]
        for sig in ("z5", "z10", "z20", "lr10"):
            b1, t1, n, g = clustered(G, f"ex{h}", [sig])
            b2, t2, _, _ = clustered(G, f"ex{h}", [sig, "p20"])
            b3, t3, _, _ = clustered(G, f"ex{h}", ["p20"])
            res.append({"h": h, "sig": sig, "n": n, "days": g, "slope": b1[1], "t": t1[1],
                        "t with p20": t2[1], "t of p20 alone": t3[1]})
    out["slopes in regime (day clustered)"] = pd.DataFrame(res)
    # same outside regime (all other known states), 3d
    res2 = []
    for lab, M in [("rising agitated", (B.regime_trend == "rising") & (B.regime_agitation == "agitated")),
                   ("falling", B.regime_trend == "falling"), ("choppy", B.regime_trend == "choppy")]:
        G = B[M & (B.pos % 3 == 0)]
        b1, t1, n, g = clustered(G, "ex3", ["z10"])
        res2.append({"regime": lab, "n": n, "slope": b1[1], "t": t1[1]})
    out["z10 3d other regimes"] = pd.DataFrame(res2)
    # by coin 3d in regime, z10
    G = R[(R.pos % 3 == 0)].dropna(subset=["ex3", "z10"])
    out["by coin 3d z10"] = G.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "rho": stats.spearmanr(x.z10, x.ex3)[0]}))
    # quintiles of z10 at 3d, in regime
    G = G.copy(); G["q"] = pd.qcut(G.z10, 5, labels=False)
    out["z10 quintiles 3d"] = G.groupby("q").agg(n=("ex3", "size"), z=("z10", "mean"), ex3=("ex3", "mean"), p20=("p20", "mean"))
    # by year of 3d slope sign
    G["year"] = G.day.dt.year
    out["by year 3d z10"] = G.groupby("year").apply(lambda x: pd.Series({"n": len(x), "rho": stats.spearmanr(x.z10, x.ex3)[0]}))
    return out
