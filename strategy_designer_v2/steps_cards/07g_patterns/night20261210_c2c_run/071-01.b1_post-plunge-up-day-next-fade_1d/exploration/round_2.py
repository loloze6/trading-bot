def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); o = b["open"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=15).std()
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).astype(int)
            # days in FA run so far
            grp = (fa != fa.shift()).cumsum()
            age = fa.groupby(grp).cumsum()
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "fa": fa, "age": age,
                "r1": r1, "z1": r1 / sd20,
                "r5": c / c.shift(5) - 1,
                "z10": (c / c.shift(10) - 1) / (sd20 * np.sqrt(10)),
                "dist_lo20": c / l.rolling(20).min() - 1,
                "dist_hi20": c / h.rolling(20).max() - 1,
                "vol_ratio": r1.rolling(5).std() / sd20,
                "gap": o / c.shift(1) - 1,
                "body": (c - o) / (h - l).replace(0, np.nan),
                "nxt": c.shift(-1) / c - 1,
                "nxt2": c.shift(-2) / c - 1,
                "nxt5": c.shift(-5) / c - 1,
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    drifts = {k: D[k].mean() for k in ["nxt", "nxt2", "nxt5"]}
    FA = D[D.fa == 1].copy()
    feats = ["age", "r1", "z1", "r5", "z10", "dist_lo20", "dist_hi20", "vol_ratio", "gap", "body"]
    res = {}
    for hz, step in [("nxt2", 2), ("nxt5", 5)]:
        x0 = FA[FA.pos % step == 0].copy()
        x0["ex"] = x0[hz] - drifts[hz]
        for f in feats:
            x = x0.dropna(subset=[f, "ex"])
            rho, p = stats.spearmanr(x[f], x["ex"])
            q = pd.qcut(x[f].rank(method="first"), 3, labels=False)
            g = x.groupby(q)["ex"].mean()
            res[(hz, f)] = {"n": len(x), "rho": rho, "p": p, "low3": g.iloc[0], "high3": g.iloc[-1]}
    out["FA_spearman_h2_h5"] = pd.DataFrame(res).T
    x = FA.dropna(subset=["nxt"]).copy(); x["ex"] = x["nxt"] - drifts["nxt"]
    out["FA_by_age_bucket_next1"] = x.groupby(pd.cut(x.age, [0, 10, 20, 40, 80, 1000]))["ex"].agg(["count", "mean", "std"])
    # book's position pnl in FA by forecast sign of alloc
    x["pnl"] = x["alloc"] * x["nxt"]
    out["FA_book_pnl"] = pd.Series({"days_pos": (x.alloc != 0).sum(), "mean_pnl_pos": x.loc[x.alloc != 0, "pnl"].mean(),
                                    "mean_ex_when_short": x.loc[x.alloc < 0, "ex"].mean(),
                                    "mean_ex_when_flat": x.loc[x.alloc == 0, "ex"].mean()})
    return out
