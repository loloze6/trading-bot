def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [2, 5, 10]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                if len(idx):
                    rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; hi = b["high"]; lo = b["low"]; o = b["open"]
            f = pd.DataFrame(index=b.index)
            f["coin"] = coin; f["win"] = w; f["pos"] = np.arange(len(b))
            f["reg"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            rng = (hi - lo).replace(0, np.nan)
            f["close_loc"] = (c - lo) / rng
            f["ret1"] = c.pct_change()
            f["ret3"] = c / c.shift(3) - 1
            f["ret5"] = c / c.shift(5) - 1
            f["ret10"] = c / c.shift(10) - 1
            f["ret20"] = c / c.shift(20) - 1
            f["range_rel"] = rng / rng.rolling(20).mean()
            f["dist_hi20"] = c / hi.rolling(20).max() - 1
            f["dist_ma20"] = c / c.rolling(20).mean() - 1
            f["vol_rel"] = b["volume"] / b["volume"].rolling(20).mean()
            f["body"] = (c - o) / rng
            f["upper_wick"] = (hi - np.maximum(c, o)) / rng
            up = (c.diff() > 0).astype(int)
            f["upstreak"] = up.groupby((up == 0).cumsum()).cumsum()
            f["vol20"] = c.pct_change().rolling(20).std()
            f["vol_ratio"] = c.pct_change().rolling(5).std() / c.pct_change().rolling(60).std()
            f["weekday"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            f["alloc"] = b["postRebalance_current_allocation"].values
            for h in H:
                fr = c.shift(-h) / c - 1
                f[f"x{h}"] = fr - drift[(coin, h)]
                f[f"s{h}"] = f[f"x{h}"] / usual[(coin, h)]
                f[f"g{h}"] = (f["pos"] % h == 0)
            rows.append(f)
    D = pd.concat(rows, ignore_index=True)
    R = D[D["reg"]]
    out = {}
    out["regime bars by coin"] = R.groupby("coin").size()
    out["drift % by coin h2/h5/h10"] = pd.DataFrame({h: {k[0]: round(v*100, 3) for k, v in drift.items() if k[1] == h} for h in H})
    feats = ["close_loc", "ret1", "ret3", "ret5", "ret10", "ret20", "range_rel", "dist_hi20", "dist_ma20", "vol_rel", "body", "upper_wick", "upstreak", "vol20", "vol_ratio"]
    res = []
    for ft in feats:
        for h in H:
            s = R[R[f"g{h}"]][[ft, f"x{h}"]].dropna()
            if len(s) < 50: continue
            q = pd.qcut(s[ft].rank(method="first"), 5, labels=False)
            m = s.groupby(q)[f"x{h}"].mean()
            top = s[q == 4][f"x{h}"]; bot = s[q == 0][f"x{h}"]
            t = stats.ttest_ind(top, bot, equal_var=False).statistic
            rho, p = stats.spearmanr(s[ft], s[f"x{h}"])
            res.append([ft, h, len(s), *[round(v * 100, 2) for v in m.values], round(t, 2), round(rho, 3), round(p, 4)])
    out["feature quintiles (excess %, q0..q4), Welch t q4-q0"] = pd.DataFrame(res, columns=["feat", "h", "n", "q0", "q1", "q2", "q3", "q4", "t", "rho", "p"])
    # close_loc by window, h2 thirds
    s = R[R["g2"]][["win", "close_loc", "x2"]].dropna()
    q = pd.qcut(s["close_loc"].rank(method="first"), 3, labels=False)
    s = s.assign(q=q)
    tab = s.groupby(["win", "q"])["x2"].mean().unstack() * 100
    tab["n"] = s.groupby("win").size()
    out["close_loc thirds x2 % by window"] = tab.round(2)
    # weekday on grid h2? use h1-like: g2 grid
    s = R[R["g2"]][["weekday", "x2"]].dropna()
    wk = s.groupby("weekday")["x2"].agg(["mean", "count", "std"])
    wk["t"] = wk["mean"] / (wk["std"] / np.sqrt(wk["count"]))
    out["weekday x2 grid"] = wk.round(4)
    s = R[R["g5"]][["win", "x5"]].dropna()
    out["x5 by window"] = s.groupby("win")["x5"].agg(["mean", "count"]).round(4)
    # combined: high ret5 AND high close_loc
    s = R[R["g2"]][["ret5", "close_loc", "x2"]].dropna()
    s["a"] = pd.qcut(s["ret5"].rank(method="first"), 2, labels=False)
    s["b"] = pd.qcut(s["close_loc"].rank(method="first"), 2, labels=False)
    out["ret5 half x close_loc half x2 %"] = (s.groupby(["a", "b"])["x2"].agg(["mean", "count"]) * [100, 1]).round(3)
    # book
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; bk.append(d)
    B = pd.concat(bk, ignore_index=True)
    out["book return all coin-days"] = B["book_return"].describe()
    # book on position days
    P = D[D["alloc"].abs() > 1e-9].copy()
    P["g1"] = D.loc[P.index, "x2"]
    pr = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            r = b["close"].shift(-1) / b["close"] - 1
            g = b["postRebalance_current_allocation"] * r
            ok = b["postRebalance_current_allocation"].abs() > 1e-9
            pr.append(pd.DataFrame({"g": g[ok], "r": r[ok], "a": b["postRebalance_current_allocation"][ok], "cl": ((b["close"]-b["low"])/(b["high"]-b["low"]).replace(0,np.nan))[ok]}))
    PR = pd.concat(pr).dropna()
    out["position bars: mean gain bps, mean alloc, mean next ret bps, n"] = pd.Series({"gain_bps": PR["g"].mean()*1e4, "alloc": PR["a"].mean(), "next_ret_bps": PR["r"].mean()*1e4, "n": len(PR)}).round(3)
    PR["cq"] = pd.qcut(PR["cl"].rank(method="first"), 5, labels=False)
    out["position gain bps by close_loc quintile"] = (PR.groupby("cq")[["g", "r"]].mean() * 1e4).round(2)
    # largest losses: what preceded
    k = max(20, len(PR) // 20)
    worst = PR.nsmallest(k, "g"); best = PR.nlargest(k, "g")
    out["worst/best 5% position bars: mean close_loc, next ret bps"] = pd.DataFrame({"worst": [worst["cl"].mean(), worst["r"].mean()*1e4], "best": [best["cl"].mean(), best["r"].mean()*1e4], "all": [PR["cl"].mean(), PR["r"].mean()*1e4]}, index=["close_loc", "next_ret_bps"]).round(3)
    return out
