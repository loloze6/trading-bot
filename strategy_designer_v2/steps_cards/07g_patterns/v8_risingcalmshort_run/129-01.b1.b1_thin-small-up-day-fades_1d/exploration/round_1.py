def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            o = b["open"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            r1 = c.pct_change()
            vol20 = np.log(c).diff().rolling(20).std()
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "r1": r1, "r1s": r1 / vol20,
                "r5s": (c / c.shift(5) - 1) / (vol20 * np.sqrt(5)),
                "r20s": (c / c.shift(20) - 1) / (vol20 * np.sqrt(20)),
                "lvr": np.log(v / v.shift(1).rolling(30).mean()),
                "near_hi": c / hi.rolling(20).max() - 1,
                "upwick": (hi - np.maximum(o, c)) / (hi - lo).replace(0, np.nan),
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "rng": (hi - lo) / c / vol20,
                "volr": vol20 / vol20.rolling(60).mean(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fwd": c.shift(-H) / c - 1,
                "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
            })
            f["fwds"] = f["fwd"] / (vol20 * np.sqrt(H))
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows, non-overlapping grid
    grid = d[d["pos"] % H == 0].dropna(subset=["fwd"])
    drift = grid.groupby("coin")["fwd"].mean()
    usual = grid.groupby("coin")["fwd"].std()
    g = grid[grid["rc"]].copy()
    g["unus"] = g["fwd"] - g["coin"].map(drift)
    g["str"] = g["unus"] / g["coin"].map(usual)
    out = {}
    out["rc grid cases, mean unusual, t"] = pd.Series({"n": len(g), "mean": g["unus"].mean(),
        "t": stats.ttest_1samp(g["unus"], 0).statistic, "total": g["fwd"].mean()})
    res = {}
    for col in ["r1s", "r5s", "r20s", "lvr", "near_hi", "upwick", "clv", "rng", "volr"]:
        x = g.dropna(subset=[col])
        try:
            q = pd.qcut(x[col], 5, labels=False, duplicates="drop")
        except Exception:
            continue
        m = x.groupby(q)["unus"].agg(["mean", "count"])
        top, bot = x[q == q.max()]["unus"], x[q == 0]["unus"]
        rho, p = stats.spearmanr(x[col], x["unus"])
        res[col] = {"q0": m["mean"].iloc[0], "q1": m["mean"].iloc[1], "q2": m["mean"].iloc[2],
                    "q3": m["mean"].iloc[3], "q4": m["mean"].iloc[-1],
                    "t_top-bot": stats.ttest_ind(top, bot, equal_var=False).statistic,
                    "rho": rho, "p": p, "n": len(x)}
    out["quintiles of feature -> unusual 5d (rising calm grid)"] = pd.DataFrame(res).T
    out["by weekday"] = g.groupby("wd")["unus"].agg(["mean", "count"])
    out["by window"] = g.groupby("win")["unus"].agg(["mean", "count"])
    out["by coin"] = g.groupby("coin")["unus"].agg(["mean", "count"])
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; t["win"] = w; dd.append(t)
    dd = pd.concat(dd)
    out["book daily return describe"] = dd["book_return"].describe()
    return out
