def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c / c.shift(1))
            mr = b["market_return"].astype(float)
            gap = lr - mr
            scale = gap.abs().shift(1).rolling(60, min_periods=20).mean()
            z = gap / scale
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "lr": lr, "mr": mr, "gap": gap, "z": z,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            vol = lr.rolling(20, min_periods=10).std()
            d["volq"] = vol / vol.rolling(250, min_periods=60).median()
            for h in (1, 3, 5):
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["fmr1"] = mr.shift(-1)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = {h: D[f"f{h}"].mean() for h in (1, 3, 5)}
    for h in (1, 3, 5):
        D[f"x{h}"] = D[f"f{h}"] - drift[h]
    D["day"] = D["ts"].dt.floor("D")
    out = {}

    def tday(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 10: return (np.nan, len(s), 0)
        g = s.groupby("day")[col].sum() - s.groupby("day")[col].size() * s[col].mean()
        n = len(g)
        se = np.sqrt((g ** 2).sum()) / s[col].size if n > 1 else np.nan
        return (s[col].mean() / se if se else np.nan, len(s), n)

    D["zq"] = pd.qcut(D["z"], 5, labels=["q1low", "q2", "q3", "q4", "q5high"])
    # 1) next-day by gap quintile, every regime
    res = []
    for (tr, q), s in D.groupby(["trend", "zq"], observed=True):
        t, n, nd = tday(s, "x1")
        res.append([tr, q, s["x1"].mean() * 100, t, n])
    out["x1 % by trend x gap quintile"] = pd.DataFrame(res, columns=["trend", "q", "x1%", "t", "n"])
    # 2) agitation inside each trend: corr of z with next day
    res = []
    for (tr, ag), s in D.groupby(["trend", "agit"]):
        s = s.dropna(subset=["z", "x1"])
        if len(s) < 50: continue
        r, p = stats.spearmanr(s["z"], s["x1"])
        lo = s[s["z"] < s["z"].quantile(0.2)]["x1"].mean() * 100
        hi = s[s["z"] > s["z"].quantile(0.8)]["x1"].mean() * 100
        res.append([tr, ag, r, p, lo, hi, len(s)])
    out["z vs next day, trend x agit"] = pd.DataFrame(res, columns=["trend", "agit", "rho", "p", "lowz x1%", "highz x1%", "n"])
    # 3) non-overlapping 3 and 5 day after gap quintile (grid)
    res = []
    for h in (3, 5):
        G = D[D["pos"] % h == 0]
        for q, s in G.groupby("zq", observed=True):
            t, n, nd = tday(s, f"x{h}")
            res.append([h, q, s[f"x{h}"].mean() * 100, t, n])
    out["x3/x5 by gap quintile, grid"] = pd.DataFrame(res, columns=["h", "q", "x%", "t", "n"])
    # 4) shared vs own: regress next day on gap and on market move
    s = D.dropna(subset=["gap", "mr", "x1"])
    X = np.column_stack([np.ones(len(s)), s["gap"], s["mr"]])
    beta, *_ = np.linalg.lstsq(X, s["x1"].values, rcond=None)
    resid = s["x1"].values - X @ beta
    cov = np.linalg.inv(X.T @ X) * resid.var()
    out["reg x1 ~ gap + market"] = pd.Series({"b_gap": beta[1], "t_gap": beta[1] / np.sqrt(cov[1, 1]),
                                             "b_mkt": beta[2], "t_mkt": beta[2] / np.sqrt(cov[2, 2]), "n": len(s)})
    # 5) by own-move size (raw lr quintile) by trend
    D["lq"] = pd.qcut(D["lr"], 5, labels=["l1", "l2", "l3", "l4", "l5"])
    res = []
    for (tr, q), s in D.groupby(["trend", "lq"], observed=True):
        t, n, nd = tday(s, "x1")
        res.append([tr, q, s["x1"].mean() * 100, t, n])
    out["x1 by own-return quintile x trend"] = pd.DataFrame(res, columns=["trend", "q", "x1%", "t", "n"])
    # 6) weekday and vol level
    D["wd"] = D["ts"].dt.dayofweek
    out["x1 by weekday"] = D.groupby("wd")["x1"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100)
    D["vq"] = pd.qcut(D["volq"], 4, labels=["v1", "v2", "v3", "v4"])
    res = []
    for (v, q), s in D.groupby(["vq", "zq"], observed=True):
        if q not in ("q1low", "q5high"): continue
        t, n, nd = tday(s, "x1")
        res.append([v, q, s["x1"].mean() * 100, t, n])
    out["x1 by vol quartile x extreme gap"] = pd.DataFrame(res, columns=["vq", "q", "x1%", "t", "n"])
    # 7) market move next day after market's own large moves
    D["mq"] = pd.qcut(D["mr"], 5, labels=["m1", "m2", "m3", "m4", "m5"])
    res = []
    for (tr, q), s in D.groupby(["trend", "mq"], observed=True):
        t, n, nd = tday(s, "x1")
        res.append([tr, q, s["x1"].mean() * 100, t, n])
    out["x1 by market-move quintile x trend"] = pd.DataFrame(res, columns=["trend", "q", "x1%", "t", "n"])
    return out
