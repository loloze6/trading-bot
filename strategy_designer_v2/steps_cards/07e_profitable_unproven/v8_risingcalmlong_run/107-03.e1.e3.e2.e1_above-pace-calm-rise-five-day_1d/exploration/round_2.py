def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["reg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["bk1"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            r = b["close"].pct_change()
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            b["sd20"] = r.rolling(20).std()
            b["sd60"] = r.rolling(60, min_periods=40).std()
            b["calmratio"] = -(b["sd20"] / b["sd60"])          # higher = recent days calmer than usual
            b["negsd20"] = -b["sd20"]
            b["tn20"] = b["r20"] / (b["sd20"] * np.sqrt(20))   # rise per unit of recent swing
            b["hi_dist20"] = b["close"] / b["close"].rolling(20).max() - 1
            b["hi_dist40"] = b["close"] / b["close"].rolling(40).max() - 1
            b["up10"] = (r > 0).rolling(10).mean()
            for h in (5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    res = []
    for h in (5, 10):
        Gall = B[B["i"] % h == 0]
        dr = Gall.groupby("coin")[f"f{h}"].mean()
        G = Gall[Gall["reg"] & Gall[f"f{h}"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(dr)
        for sig in ["hi_dist20", "hi_dist40", "negsd20", "calmratio", "tn20", "up10", "r20"]:
            g = G[[sig, "ex", "day", "coin", "r20"]].dropna()
            if len(g) < 30: continue
            x = (g[sig] - g[sig].mean()) / g[sig].std()
            e = g["ex"] - g["ex"].mean()
            slope = (x * e).sum() / (x * x).sum()
            u = x * (e - slope * x)
            uc = u.groupby(g["day"]).sum()
            se = np.sqrt((uc ** 2).sum()) / (x * x).sum()
            # partial on r20
            X = np.column_stack([np.ones(len(g)), x, (g["r20"] - g["r20"].mean()) / g["r20"].std()])
            beta, *_ = np.linalg.lstsq(X, g["ex"].values, rcond=None)
            resid = g["ex"].values - X @ beta
            XtXi = np.linalg.inv(X.T @ X)
            S = pd.DataFrame(X * resid[:, None]).groupby(g["day"].values).sum().values
            V = XtXi @ (S.T @ S) @ XtXi
            q = pd.qcut(x.rank(method="first"), 3, labels=False)
            m = g.groupby(q.values)["ex"].mean()
            res.append({"h": h, "sig": sig, "n": len(g), "days": g["day"].nunique(),
                        "slope_per_sd": slope, "t_day": slope / se,
                        "partial_r20": beta[1], "t_partial": beta[1] / np.sqrt(V[1, 1]),
                        "low": m.iloc[0], "high": m.iloc[2]})
    out["signals"] = pd.DataFrame(res)
    # robustness of hi_dist20 at 10d by coin / year
    h = 10
    Gall = B[B["i"] % h == 0]
    dr = Gall.groupby("coin")[f"f{h}"].mean()
    G = Gall[Gall["reg"] & Gall["f10"].notna()].copy()
    G["ex"] = G["f10"] - G["coin"].map(dr)
    G["near"] = G["hi_dist20"] >= G["hi_dist20"].median()
    G["year"] = G["day"].dt.year
    out["hi20_by_coin"] = G.pivot_table(index="coin", columns="near", values="ex", aggfunc=["mean", "size"])
    out["hi20_by_year"] = G.pivot_table(index="year", columns="near", values="ex", aggfunc=["mean", "size"])
    # book by window & leave-one-window-out
    R = B[B["reg"] & B["bk1"].notna()]
    bw = R.groupby("win")["bk1"].agg(["size", "sum"])
    out["book_by_window"] = bw.sort_values("sum", ascending=False)
    # book in position split by hi_dist20 at entry
    P = R[R["pos"] > 0].copy()
    P["hiq"] = pd.qcut(P["hi_dist20"].rank(method="first"), 3, labels=False)
    out["book_inpos_by_hi20_tercile"] = P.groupby("hiq")["bk1"].agg(["size", "mean"])
    P["sdq"] = pd.qcut(P["sd20"].rank(method="first"), 3, labels=False)
    out["book_inpos_by_sd20_tercile"] = P.groupby("sdq")["bk1"].agg(["size", "mean"])
    return out
