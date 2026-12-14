def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            if len(b) < 30:
                continue
            ts = pd.to_datetime(b["timestamp"])
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            cl = 2 * (b["close"] - b["low"]) / rng - 1
            r0 = b["close"].pct_change()
            vol = r0.rolling(30, min_periods=15).std()
            r5 = b["close"] / b["close"].shift(5) - 1
            r20 = b["close"] / b["close"].shift(20) - 1
            nxt = b["close"].shift(-1) / b["close"] - 1
            n3 = b["close"].shift(-3) / b["close"] - 1
            grid3 = (np.arange(len(b)) % 3 == 0)
            df = pd.DataFrame({
                "coin": coin, "win": w, "day": ts.dt.floor("D"),
                "wd": ts.dt.weekday, "year": ts.dt.year,
                "cl": cl, "r0": r0, "z0": r0 / vol, "r5z": r5 / (vol * np.sqrt(5)),
                "r20z": r20 / (vol * np.sqrt(20)),
                "rngz": (rng / b["close"]) / vol,
                "nxt": nxt, "n3": n3, "g3": grid3,
                "alloc": b["postRebalance_current_allocation"],
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = d.groupby("coin")["nxt"].mean()
    mu3 = d[d.g3].groupby("coin")["n3"].mean()
    d["ex"] = d["nxt"] - d["coin"].map(mu)
    d["ex3"] = d["n3"] - d["coin"].map(mu3)

    def tstat(x, days):
        s = pd.DataFrame({"x": x, "d": days}).dropna()
        if len(s) < 5:
            return (np.nan, np.nan, len(s), 0)
        m = s.x.mean()
        dev = (s.x - m).groupby(s.d).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / len(s)
        return (m * 100, m / se if se > 0 else np.nan, len(s), G)

    def tab(sub, col, target="ex", q=5):
        s = sub.dropna(subset=[col, target]).copy()
        s["bin"] = pd.qcut(s[col], q, labels=False, duplicates="drop")
        out = {}
        for k, g in s.groupby("bin"):
            m, t, n, G = tstat(g[target], g["day"])
            out[k] = {"lo": g[col].min(), "hi": g[col].max(), "mean%": m, "t": t, "n": n, "days": G}
        return pd.DataFrame(out).T

    R = d[d.reg]
    res = {}
    res["n_regime_bars"] = len(R)
    res["cl_quint_ex1"] = tab(R, "cl")
    res["z0_quint_ex1"] = tab(R, "z0")
    res["r5z_quint_ex1"] = tab(R, "r5z")
    res["r20z_quint_ex1"] = tab(R, "r20z")
    res["rngz_quint_ex1"] = tab(R, "rngz")
    R3 = R[R.g3]
    res["cl_quint_ex3_grid"] = tab(R3, "cl", "ex3")
    res["r5z_quint_ex3_grid"] = tab(R3, "r5z", "ex3")
    res["r20z_quint_ex3_grid"] = tab(R3, "r20z", "ex3")
    # high close split by today's sign
    hi = R[R.cl > 0]
    o = {}
    for k, g in hi.groupby(hi.r0 > 0):
        o["up_day" if k else "down_day"] = dict(zip(["mean%", "t", "n", "days"], tstat(g.ex, g.day)))
    res["highclose_by_daysign"] = pd.DataFrame(o).T
    o = {}
    for k, g in R.groupby("wd"):
        o[k] = dict(zip(["mean%", "t", "n", "days"], tstat(g.ex, g.day)))
    res["weekday_ex1"] = pd.DataFrame(o).T
    o = {}
    for k, g in R.groupby("year"):
        o[k] = dict(zip(["mean%", "t", "n", "days"], tstat(g.ex, g.day)))
    res["year_ex1"] = pd.DataFrame(o).T
    # book on regime: position sign
    o = {}
    s = R.dropna(subset=["alloc", "nxt"])
    s = s.assign(g=s.alloc * s.nxt, side=np.sign(s.alloc))
    for k, g in s.groupby("side"):
        o[k] = {"n": len(g), "mean_gain_bps": g.g.mean() * 1e4, "mean_alloc": g.alloc.mean(), "mean_ex%": g.ex.mean() * 100}
    res["book_by_side"] = pd.DataFrame(o).T
    return res
