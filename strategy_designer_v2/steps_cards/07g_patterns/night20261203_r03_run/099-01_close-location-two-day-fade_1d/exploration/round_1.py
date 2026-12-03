def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [2, 5, 10]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; hi = b["high"]; lo = b["low"]; o = b["open"]
            f = pd.DataFrame({"coin": coin, "win": w})
            f = pd.DataFrame(index=b.index)
            f["coin"] = coin; f["win"] = w; f["pos"] = np.arange(len(b))
            f["reg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rng = (hi - lo).replace(0, np.nan)
            f["close_loc"] = (c - lo) / rng
            f["ret1"] = c.pct_change()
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
            f["weekday"] = pd.to_datetime(b["timestamp"]).dt.weekday
            for h in H:
                fr = c.shift(-h) / c - 1
                f[f"x{h}"] = fr - drift[(coin, h)]
                f[f"g{h}"] = (f["pos"] % h == 0)
            rows.append(f)
    D = pd.concat(rows, ignore_index=True)
    R = D[D["reg"]]
    out = {}
    out["regime bars by coin"] = R.groupby("coin").size()
    feats = ["close_loc", "ret1", "ret5", "ret10", "ret20", "range_rel", "dist_hi20", "dist_ma20", "vol_rel", "body", "upper_wick", "upstreak", "vol20"]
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
    wk = []
    for h in [2]:
        s = R[R["g1"] if "g1" in R else R["g2"]]
    s = R[["weekday", "x2"]].dropna()
    wk = s.groupby("weekday")["x2"].agg(["mean", "count", "std"])
    wk["t"] = wk["mean"] / (wk["std"] / np.sqrt(wk["count"]))
    out["weekday x2 (overlapping, info)"] = wk
    s = R[R["g5"]][["win", "x5"]].dropna()
    out["x5 by window"] = s.groupby("win")["x5"].agg(["mean", "count"])
    # book: daily returns in regime
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; bk.append(d)
    B = pd.concat(bk)
    out["book return mean/std all days"] = B["book_return"].describe()
    return out
