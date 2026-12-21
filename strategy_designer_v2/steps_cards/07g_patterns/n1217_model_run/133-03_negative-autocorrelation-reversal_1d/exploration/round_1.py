def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            nxt = c.shift(-1) / c - 1
            sd = r.rolling(60, min_periods=20).std()
            rho = r.rolling(60, min_periods=40).apply(lambda x: pd.Series(x).autocorr(1), raw=True)
            rng = (b["high"] - b["low"]) / c
            clv = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            vol = b["volume"].astype(float)
            vrel = vol / vol.rolling(30, min_periods=10).mean()
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            alloc = b["postRebalance_current_allocation"].astype(float)
            gain = alloc * nxt
            d = pd.DataFrame({
                "coin": coin, "w": w, "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "nxt": nxt, "z": r / sd, "rho": rho, "rng": rng, "clv": clv,
                "vrel": vrel, "r5z": r5 / (sd * np.sqrt(5)), "r20z": r20 / (sd * np.sqrt(20)),
                "fc": b["forecast"].astype(float), "alloc": alloc, "gain": gain,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["nxt", "r"])
    mean_by_coin = D.groupby("coin")["nxt"].mean()
    D["ex"] = D["nxt"] - D["coin"].map(mean_by_coin)
    D["day"] = D["ts"].dt.floor("D")

    def tday(s, idx):
        x = pd.DataFrame({"v": s, "day": D.loc[idx, "day"]}).dropna()
        g = x.groupby("day")["v"].sum()
        m = x["v"].mean()
        se = g.std(ddof=1) * np.sqrt(len(g)) / len(x)
        return m, m / se if se > 0 else np.nan, len(x), len(g)

    out = {}

    # 1. Reversal payoff -sign(r)*ex by rho bucket and by z bucket
    D["rev"] = -np.sign(D["r"]) * D["ex"]
    D["rhob"] = pd.cut(D["rho"], [-1, -0.15, -0.05, 0.05, 0.15, 1])
    res = []
    for k, g in D.groupby("rhob", observed=True):
        m, t, n, nd = tday(g["rev"], g.index)
        res.append((str(k), m, t, n))
    out["reversal by rho bucket"] = pd.DataFrame(res, columns=["rho", "mean_rev", "t", "n"])

    D["zb"] = pd.cut(D["z"], [-99, -2, -1, -0.3, 0.3, 1, 2, 99])
    res = []
    for k, g in D.groupby("zb", observed=True):
        m, t, n, nd = tday(g["ex"], g.index)
        res.append((str(k), m, t, n))
    out["next excess return by today's z"] = pd.DataFrame(res, columns=["z", "mean_ex", "t", "n"])

    # 2. by regime: next excess return after up vs down days
    res = []
    for (tr, ag), g in D.groupby(["trend", "agit"]):
        m, t, n, nd = tday(g["rev"], g.index)
        mu, tu, nu, _ = tday(g["ex"], g.index)
        res.append((tr, ag, m, t, mu, tu, n))
    out["reversal and mean excess by regime"] = pd.DataFrame(res, columns=["trend", "agit", "rev", "t_rev", "ex", "t_ex", "n"])

    # 3. large moves by regime: z>2 / z<-2
    res = []
    for (tr, side), g in D.assign(side=np.where(D["z"] > 1.5, "big up", np.where(D["z"] < -1.5, "big down", "mid"))).groupby(["trend", "side"]):
        m, t, n, nd = tday(g["ex"], g.index)
        res.append((tr, side, m, t, n))
    out["next ex after big moves by trend"] = pd.DataFrame(res, columns=["trend", "side", "ex", "t", "n"])

    # 4. weekday
    res = []
    for k, g in D.groupby(D["ts"].dt.weekday):
        m, t, n, nd = tday(g["ex"], g.index)
        res.append((k, m, t, n))
    out["next ex by weekday of signal bar"] = pd.DataFrame(res, columns=["wd", "ex", "t", "n"])

    # 5. close location value
    D["clvb"] = pd.qcut(D["clv"], 5)
    res = []
    for k, g in D.groupby("clvb", observed=True):
        m, t, n, nd = tday(g["ex"], g.index)
        res.append((str(k), m, t, n))
    out["next ex by close location"] = pd.DataFrame(res, columns=["clv", "ex", "t", "n"])

    # 6. volume surge x direction
    D["vb"] = pd.qcut(D["vrel"], 4)
    res = []
    for k, g in D.groupby("vb", observed=True):
        m, t, n, nd = tday(g["rev"], g.index)
        res.append((str(k), m, t, n))
    out["reversal by relative volume"] = pd.DataFrame(res, columns=["vrel", "rev", "t", "n"])

    # 7. 5d and 20d z buckets
    for col in ["r5z", "r20z"]:
        D[col + "b"] = pd.qcut(D[col], 5)
        res = []
        for k, g in D.groupby(col + "b", observed=True):
            m, t, n, nd = tday(g["ex"], g.index)
            res.append((str(k), m, t, n))
        out["next ex by " + col] = pd.DataFrame(res, columns=[col, "ex", "t", "n"])

    # 8. book gain by regime
    res = []
    for (tr, ag), g in D.groupby(["trend", "agit"]):
        res.append((tr, ag, g["gain"].mean(), g["gain"].mean() / g["gain"].std() * np.sqrt(len(g)), len(g)))
    out["book bar gain by regime"] = pd.DataFrame(res, columns=["trend", "agit", "gain", "t", "n"])
    return out
