def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        allg = []
        per = {}
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            fwd = np.full(n, np.nan)
            fwd[:n-H] = c[H:] / c[:n-H] - 1
            b = b.assign(fwd=fwd)
            rng = (b["high"] - b["low"]) / b["close"]
            b["rr"] = rng / rng.shift(1).rolling(5).mean()
            b["rr20"] = rng / rng.shift(1).rolling(20).mean()
            b["ret1"] = b["close"].pct_change()
            b["ret5"] = b["close"] / b["close"].shift(5) - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["clpos"] = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["vr"] = b["volume"] / b["volume"].shift(1).rolling(20).mean()
            b["dist20hi"] = b["close"] / b["high"].rolling(20).max() - 1
            b["dist20lo"] = b["close"] / b["low"].rolling(20).min() - 1
            b["vol20"] = b["ret1"].rolling(20).std()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["grid"] = (np.arange(n) % H == 0)
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            allg.append(b.loc[b["grid"], "fwd"].dropna())
            per[w] = b
        drift = pd.concat(allg).mean()
        for w, b in per.items():
            b["ex"] = b["fwd"] - drift
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    g = df[df["grid"] & df["ex"].notna() & (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")].copy()
    out = {"n_grid_cc": len(g), "mean_ex_cc": g["ex"].mean()}

    def clt(x, y, d):
        sub = pd.DataFrame({"x": x, "y": y, "d": d}).dropna()
        if len(sub) < 30: return (np.nan, np.nan, len(sub))
        xm = sub.x - sub.x.mean()
        beta = (xm * (sub.y - sub.y.mean())).sum() / (xm**2).sum()
        e = sub.y - sub.y.mean() - beta * xm
        s = (xm * e).groupby(sub.d).sum()
        G = len(s)
        se = np.sqrt((s**2).sum() * G / (G - 1)) / (xm**2).sum()
        corr = stats.spearmanr(sub.x, sub.y).correlation
        return (beta / se, corr, len(sub))

    feats = ["rr", "rr20", "ret1", "ret5", "ret20", "clpos", "vr", "dist20hi", "dist20lo", "vol20", "forecast"]
    res = {}
    for f in feats:
        t, rho, n = clt(g[f], g["ex"], g["day"])
        q = g[[f, "ex"]].dropna()
        try:
            qq = pd.qcut(q[f].rank(method="first"), 4, labels=False)
            m = q.groupby(qq)["ex"].mean()
        except Exception:
            m = pd.Series([np.nan]*4)
        res[f] = {"t_clustered": t, "spearman": rho, "n": n, "q1": m.iloc[0], "q2": m.iloc[1], "q3": m.iloc[2], "q4": m.iloc[3]}
    out["features_cc"] = pd.DataFrame(res).T
    # same in all regimes for contrast
    gall = df[df["grid"] & df["ex"].notna()]
    res2 = {}
    for f in feats[:-1]:
        t, rho, n = clt(gall[f], gall["ex"], gall["day"])
        res2[f] = {"t": t, "rho": rho, "n": n}
    out["features_all"] = pd.DataFrame(res2).T
    out["by_weekday_cc"] = g.groupby("wd")["ex"].agg(["mean", "count"])
    out["by_window_cc"] = g.groupby("win")["ex"].agg(["mean", "count"])
    out["by_coin_cc"] = g.groupby("coin")["ex"].agg(["mean", "count"])
    # rr x sign of day
    g["up"] = g["ret1"] > 0
    g["rrq"] = pd.qcut(g["rr"].rank(method="first"), 3, labels=["narrow", "mid", "wide"])
    out["rr_by_sign"] = g.groupby(["rrq", "up"])["ex"].agg(["mean", "count"])
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, win=w))
    D = pd.concat(dd)
    out["book_mean_by_coin_bps"] = D.groupby("coin")["book_return"].mean() * 1e4
    return out
