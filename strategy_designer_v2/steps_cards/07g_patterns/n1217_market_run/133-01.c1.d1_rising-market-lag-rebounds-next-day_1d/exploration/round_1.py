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
            scale = gap.abs().rolling(60, min_periods=20).mean().shift(1)
            z = gap / scale
            n = len(b)
            fwd1 = c.shift(-1) / c - 1
            fwd3 = c.shift(-3) / c - 1
            fwd5 = c.shift(-5) / c - 1
            pos = np.arange(n)
            df = pd.DataFrame({"coin": coin, "win": w, "day": b["timestamp"].astype(str).str[:10],
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "gap": gap, "z": z, "mr": mr, "lr": lr,
                               "fwd1": fwd1, "fwd3": fwd3.where(pos % 3 == 0), "fwd5": fwd5.where(pos % 5 == 0),
                               "alloc": b["postRebalance_current_allocation"]})
            rows.append(df)
    P = pd.concat(rows, ignore_index=True)
    for h in ["fwd1", "fwd3", "fwd5"]:
        mu = P.groupby("coin")[h].transform("mean")
        P["x" + h] = P[h] - mu
    P = P.dropna(subset=["z"])
    P["zq"] = pd.qcut(P["z"], 5, labels=["q1lag", "q2", "q3", "q4", "q5lead"])
    P["mq"] = pd.qcut(P["mr"], 5, labels=["m1down", "m2", "m3", "m4", "m5up"])
    def summ(g, col):
        s = g[col].dropna()
        if len(s) < 10: return pd.Series({"n": len(s), "mean%": np.nan, "t": np.nan})
        d = g.dropna(subset=[col]).groupby("day")[col].sum()
        t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series({"n": len(s), "mean%": 100 * s.mean(), "t": t})
    out = {}
    out["gapq_all_x1"] = P.groupby("zq").apply(lambda g: summ(g, "xfwd1"))
    out["gapq_trend_x1"] = P.groupby(["trend", "zq"]).apply(lambda g: summ(g, "xfwd1"))
    out["gapq_trend_x3"] = P.groupby(["trend", "zq"]).apply(lambda g: summ(g, "xfwd3"))
    out["gapq_agit_x1"] = P.groupby(["agit", "zq"]).apply(lambda g: summ(g, "xfwd1"))
    out["mktq_trend_x1"] = P.groupby(["trend", "mq"]).apply(lambda g: summ(g, "xfwd1"))
    out["mktq_x3"] = P.groupby("mq").apply(lambda g: summ(g, "xfwd3"))
    # regression of next day on gap part and shared part
    Q = P.dropna(subset=["xfwd1", "gap", "mr"])
    X = np.column_stack([np.ones(len(Q)), Q["gap"], Q["mr"]])
    beta, *_ = np.linalg.lstsq(X, Q["xfwd1"].values, rcond=None)
    res = Q["xfwd1"].values - X @ beta
    XtXi = np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(XtXi) * res.var(ddof=3))
    out["reg_x1_on_gap_mkt"] = pd.DataFrame({"beta": beta, "t": beta / se}, index=["const", "gap", "mkt"])
    out["weekday_x1"] = P.groupby("wd").apply(lambda g: summ(g, "xfwd1"))
    # book days
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            D.append(d.assign(coin=coin, win=w))
    D = pd.concat(D, ignore_index=True)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book_by_weekday_bps"] = D.groupby("wd")["book_return"].agg(lambda s: 1e4 * s.mean())
    out["book_by_window_bps"] = D.groupby("win")["book_return"].agg(["count", lambda s: 1e4 * s.mean()])
    return out
