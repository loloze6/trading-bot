def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    frames = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            for H in (5, 10, 20):
                b[f"fwd{H}"] = c.shift(-H) / c - 1
            b["sd30"] = r1.rolling(30, min_periods=20).std()
            b["s20"] = (c / c.shift(20) - 1) / (b["sd30"] * np.sqrt(20))
            b["s10"] = (c / c.shift(10) - 1) / (b["sd30"] * np.sqrt(10))
            hi = b["high"].astype(float).rolling(20).max(); lo = b["low"].astype(float).rolling(20).min()
            b["pos20"] = (c - lo) / (hi - lo)
            b["dd20"] = (c / hi - 1) / b["sd30"]
            hi40 = b["high"].astype(float).rolling(40, min_periods=30).max(); lo40 = b["low"].astype(float).rolling(40, min_periods=30).min()
            b["pos40"] = (c - lo40) / (hi40 - lo40)
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            prev = b["regime_trend"].where(b["regime_trend"] != "choppy").ffill()
            b["prevtrend"] = prev.fillna("none")
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            frames.append(b)
    B = pd.concat(frames, ignore_index=True)
    out = {"cc bars": int(B["cc"].sum())}
    for H in (5, 10, 20):
        g = B[B["pos"] % H == 0].dropna(subset=[f"fwd{H}"])
        drift = g.groupby("coin")[f"fwd{H}"].mean()
        B[f"ex{H}"] = -(B[f"fwd{H}"] - B["coin"].map(drift))
    # robustness over grid offsets, H=10
    res = []
    for col in ["s20", "s10", "pos20", "pos40", "dd20"]:
        for H in (5, 10, 20):
            sps = []; ns = []; lowq = []; hiq = []
            for off in range(H):
                g = B[B["cc"] & ((B["pos"] - off) % H == 0)].dropna(subset=[col, f"ex{H}"])
                if len(g) < 10: continue
                sps.append(stats.spearmanr(g[col], g[f"ex{H}"]).correlation); ns.append(len(g))
                med = g[col].median()
                lowq.append(g.loc[g[col] <= med, f"ex{H}"].mean()); hiq.append(g.loc[g[col] > med, f"ex{H}"].mean())
            res.append({"col": col, "H": H, "mean_spearman": np.mean(sps), "share_neg": np.mean(np.array(sps) < 0),
                        "n_per_grid": np.mean(ns), "ex_low_half": np.mean(lowq), "ex_high_half": np.mean(hiq)})
    out["offset robustness"] = pd.DataFrame(res)
    # H=10 offset 0: pos20 x s20 joint
    g = B[B["cc"] & (B["pos"] % 10 == 0)].dropna(subset=["s20", "pos20", "ex10"])
    X = np.column_stack([np.ones(len(g)), g["s20"], g["pos20"]])
    beta, *_ = np.linalg.lstsq(X, g["ex10"], rcond=None)
    resid = g["ex10"] - X @ beta
    s2 = resid.var(ddof=3); cov = s2 * np.linalg.inv(X.T @ X)
    out["joint ols ex10 ~ s20 + pos20"] = pd.Series({"b_s20": beta[1], "t_s20": beta[1]/np.sqrt(cov[1,1]),
                                                       "b_pos20": beta[2], "t_pos20": beta[2]/np.sqrt(cov[2,2]), "n": len(g)})
    # by previous trend
    t = g.groupby("prevtrend")["ex10"].agg(["count", "mean", "std"]); t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"]))
    out["ex10 by previous trend"] = t
    # rises in cc: does short pay after rises?
    t2 = g.assign(up=g["s20"] > 0).groupby("up")["ex10"].agg(["count", "mean", "std"]); t2["t"] = t2["mean"]/(t2["std"]/np.sqrt(t2["count"]))
    out["ex10 by s20 sign"] = t2
    # by window of cc cases
    out["cc cases by window"] = g.groupby("win")["ex10"].agg(["count", "mean"])
    # book daily return days in cc vs out
    bd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w]
            if len(bb) != len(d): continue
            d = d.copy(); d["cc"] = ((bb["regime_trend"].values == "choppy") & (bb["regime_agitation"].values == "calm"))
            d["alloc"] = bb["postRebalance_current_allocation"].astype(float).values
            d["nextret"] = d["coin_return"].shift(-1)
            bd.append(d)
    D = pd.concat(bd)
    held = D[D["alloc"] < 0]
    out["short-held days"] = pd.Series({"n": len(held), "mean next coin ret": held["nextret"].mean(),
                                        "t": stats.ttest_1samp(held["nextret"].dropna(), 0).statistic})
    return out
