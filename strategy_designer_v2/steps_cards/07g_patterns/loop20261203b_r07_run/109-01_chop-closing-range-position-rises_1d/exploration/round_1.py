def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            hi = b["high"].astype(float); lo = b["low"].astype(float); op = b["open"].astype(float)
            fwd = c.shift(-H) / c - 1
            r1 = c.pct_change()
            r5 = c / c.shift(5) - 1
            r10 = c / c.shift(10) - 1
            r20 = c / c.shift(20) - 1
            mx30 = c.rolling(30).max(); mn30 = c.rolling(30).min()
            pos30 = (c - mn30) / (mx30 - mn30)
            mx10 = c.rolling(10).max(); mn10 = c.rolling(10).min()
            pos10 = (c - mn10) / (mx10 - mn10)
            vol20 = r1.rolling(20).std()
            vol5 = r1.rolling(5).std()
            rng = (hi - lo) / c
            clv = (c - lo) / (hi - lo)
            rngz = rng / rng.rolling(20).mean()
            vchg = b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "w": w, "fwd": fwd, "r1": r1, "r5": r5, "r10": r10, "r20": r20,
                               "pos30": pos30, "pos10": pos10, "vol20": vol20, "volratio": vol5 / vol20,
                               "rng": rng, "rngz": rngz, "clv": clv, "vratio": vchg,
                               "trend": b["regime_trend"], "ag": b["regime_agitation"],
                               "wd": ts.dt.weekday, "yr": ts.dt.year, "day": ts.dt.floor("D"),
                               "alloc": b["postRebalance_current_allocation"].astype(float),
                               "grid": (np.arange(len(b)) % H == 0)})
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin: mean of non-overlapping 5-bar returns over all windows
    g = D[D.grid & D.fwd.notna()]
    drift = g.groupby("coin")["fwd"].mean()
    D["ex"] = D["fwd"] - D["coin"].map(drift)
    R = D[(D.trend == "choppy") & (D.ag == "agitated") & D.grid & D.ex.notna()].copy()
    out = {"n regime grid cases": len(R), "coins cases": R.groupby("coin").size()}
    def daily_t(sub, col="ex"):
        s = sub.groupby("day")[col].sum()
        n = sub.groupby("day").size()
        m = sub[col].mean()
        dev = (sub[col] - m).groupby(sub["day"]).sum()
        se = np.sqrt((dev**2).sum()) / len(sub)
        return m, m / se if se > 0 else np.nan, len(sub), len(s)
    res = []
    for f in ["pos30", "pos10", "r1", "r5", "r10", "r20", "vol20", "volratio", "rng", "rngz", "clv", "vratio"]:
        sub = R[R[f].notna()].copy()
        sub["q"] = pd.qcut(sub[f].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        for q in ["lo", "mid", "hi"]:
            m, t, n, nd = daily_t(sub[sub.q == q])
            res.append({"feat": f, "q": q, "mean_ex": round(m, 4), "t": round(t, 2), "n": n, "days": nd})
        # spearman
        rho, p = stats.spearmanr(sub[f], sub["ex"])
        res.append({"feat": f, "q": "rho", "mean_ex": round(rho, 3), "t": round(p, 3), "n": len(sub), "days": 0})
    out["terciles"] = pd.DataFrame(res)
    wdres = []
    for wd in range(7):
        s = R[R.wd == wd]
        if len(s) > 5:
            m, t, n, nd = daily_t(s); wdres.append({"wd": wd, "m": round(m, 4), "t": round(t, 2), "n": n})
    out["weekday"] = pd.DataFrame(wdres)
    yres = []
    for y, s in R.groupby("yr"):
        m, t, n, nd = daily_t(s); yres.append({"yr": y, "m": round(m, 4), "t": round(t, 2), "n": n})
    out["year"] = pd.DataFrame(yres)
    wres = []
    for w, s in R.groupby("w"):
        m, t, n, nd = daily_t(s); wres.append({"w": w, "m": round(m, 4), "t": round(t, 2), "n": n})
    out["window"] = pd.DataFrame(wres)
    # whole regime mean excess
    m, t, n, nd = daily_t(R)
    out["regime all"] = f"mean ex {m:.4f} t {t:.2f} n {n} days {nd}"
    return out
