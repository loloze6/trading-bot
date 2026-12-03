def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 2
    drift = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                rets.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(rets) if rets else 0.0
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c = b["open"], b["high"], b["low"], b["close"]
            rng = h - l
            mr = rng.shift(1).rolling(30, min_periods=20).mean()
            prev = c.shift(1)
            up = (c > prev)
            streak = up.astype(int).groupby((up != up.shift()).cumsum()).cumsum() * up
            run_r = pd.Series(np.nan, index=b.index)
            # size of the current up run in usual ranges
            start_close = c.where(~up).ffill().shift(0)
            last_down_close = c.where(~up).ffill()
            run_r = (c - last_down_close) / mr
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "ret_r": (c - prev) / mr,
                "cl": (c - l) / rng.replace(0, np.nan),
                "upsh": (h - np.maximum(o, c)) / mr,
                "streak": streak, "run_r": run_r,
                "fc": b["forecast"],
                "fwd": c.shift(-H) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "pos": b["postRebalance_current_allocation"],
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            f = f.iloc[::H]
            rows.append(f)
    d = pd.concat(rows)
    d = d[(d.trend == "choppy") & (d.agit == "calm")].dropna(subset=["fwd"])
    d["su"] = -(d["fwd"] - d["coin"].map(drift))
    d["prod"] = d.ret_r.clip(lower=0) * d.cl

    def daypool(s, days):
        x = pd.DataFrame({"s": s, "day": days}).dropna()
        g = x.groupby("day")["s"].sum()
        n = len(x); D = len(g)
        m = x.s.mean()
        dev = (x.s - m).groupby(x.day).sum()
        se = np.sqrt((dev ** 2).sum() * D / max(D - 1, 1)) / n
        return m, m / se if se > 0 else np.nan, n, D

    out = {}
    res = []
    for name, mask in {
        "all regime": d.ret_r.notna(),
        "down/flat days": d.ret_r <= 0,
        "up days": d.ret_r > 0,
        "up, prod top half": (d.ret_r > 0) & (d["prod"] > d.loc[d.ret_r > 0, "prod"].median()),
        "up, prod bottom half": (d.ret_r > 0) & (d["prod"] <= d.loc[d.ret_r > 0, "prod"].median()),
        "up, ret_r top half": (d.ret_r > 0) & (d.ret_r > d.loc[d.ret_r > 0, "ret_r"].median()),
        "up, ret_r bottom half": (d.ret_r > 0) & (d.ret_r <= d.loc[d.ret_r > 0, "ret_r"].median()),
        "streak>=2": d.streak >= 2,
        "streak==1": d.streak == 1,
        "streak==0": d.streak == 0,
        "forecast<0": d.fc < 0,
        "forecast==0": d.fc == 0,
    }.items():
        m, t, n, D = daypool(d.loc[mask, "su"], d.loc[mask, "day"])
        res.append({"group": name, "mean": m, "t_day": t, "n": n, "days": D})
    out["groups"] = pd.DataFrame(res).set_index("group").round(4)
    u = d[d.ret_r > 0].dropna(subset=["prod", "run_r"])
    rs = []
    for feat in ["ret_r", "cl", "prod", "run_r", "streak", "upsh", "fc"]:
        x = u[[feat, "su"]].dropna()
        rho, p = stats.spearmanr(x[feat], x.su)
        rs.append({"feat": feat, "n": len(x), "spearman": rho, "p": p})
    out["up days: rank corr with short unusual"] = pd.DataFrame(rs).set_index("feat").round(4)
    # run_r graded on all regime grid cells (0 on down days)
    x = d.dropna(subset=["run_r"]).copy()
    x["run_r"] = x.run_r.clip(lower=0)
    q = pd.qcut(x.run_r.rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    g = x.groupby(q)["su"].agg(["count", "mean", "std"])
    g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
    out["run_r quartiles (all cells)"] = g.round(4)
    # robustness: up-day top-half ret_r by window group and coin
    top = u[u.ret_r > u.ret_r.median()]
    out["top ret_r up days by coin"] = top.groupby("coin")["su"].agg(["count", "mean"]).round(4)
    out["top ret_r up days by year"] = top.groupby(top.day.dt.year)["su"].agg(["count", "mean"]).round(4)
    out["all cells by year"] = d.groupby(d.day.dt.year)["su"].agg(["count", "mean"]).round(4)
    # multivariate OLS on up days: su ~ ret_r + cl + upsh
    X = u[["ret_r", "cl", "upsh"]].dropna()
    y = u.loc[X.index, "su"]
    A = np.column_stack([np.ones(len(X)), X.values])
    beta, *_ = np.linalg.lstsq(A, y.values, rcond=None)
    resid = y.values - A @ beta
    s2 = resid @ resid / (len(y) - A.shape[1])
    se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))
    out["ols up days su~ret_r+cl+upsh"] = pd.DataFrame({"beta": beta, "t": beta / se}, index=["const", "ret_r", "cl", "upsh"]).round(4)
    return out
