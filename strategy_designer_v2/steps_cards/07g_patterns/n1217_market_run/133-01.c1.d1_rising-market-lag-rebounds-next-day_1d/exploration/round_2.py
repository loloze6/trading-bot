def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c / c.shift(1))
            mr = b["market_return"].astype(float)
            gap = lr - mr
            scale = gap.abs().rolling(60, min_periods=20).mean().shift(1)
            mscale = mr.abs().rolling(60, min_periods=20).mean().shift(1)
            n = len(b)
            fwd1 = c.shift(-1) / c - 1
            fwd2 = (c.shift(-2) / c - 1).where(np.arange(n) % 2 == 0)
            ts = pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({"coin": coin, "win": w, "day": ts.dt.strftime("%Y-%m-%d"),
                                      "year": ts.dt.year,
                                      "trend": b["regime_trend"], "agit": b["regime_agitation"],
                                      "gap": gap, "z": gap / scale, "mr": mr, "mz": mr / mscale,
                                      "fwd1": fwd1, "fwd2": fwd2}))
    P = pd.concat(rows, ignore_index=True)
    for h in ["fwd1", "fwd2"]:
        P["x" + h] = P[h] - P.groupby("coin")[h].transform("mean")
    P = P.dropna(subset=["z", "mz"])

    def clus_reg(Q, ycol, xcols):
        Q = Q.dropna(subset=[ycol] + xcols)
        X = np.column_stack([np.ones(len(Q))] + [Q[x].values for x in xcols])
        y = Q[ycol].values
        XtXi = np.linalg.inv(X.T @ X)
        beta = XtXi @ X.T @ y
        e = y - X @ beta
        S = np.zeros((X.shape[1], X.shape[1]))
        for _, idx in Q.reset_index(drop=True).groupby("day").indices.items():
            s = (X[idx] * e[idx, None]).sum(0)
            S += np.outer(s, s)
        V = XtXi @ S @ XtXi
        return pd.DataFrame({"beta": beta, "t_dayclus": beta / np.sqrt(np.diag(V)),
                             "n": len(Q), "days": Q["day"].nunique()},
                            index=["const"] + xcols)

    def summ(g, col):
        g = g.dropna(subset=[col])
        if len(g) < 10:
            return pd.Series({"n": len(g), "days": 0, "mean%": np.nan, "t": np.nan})
        d = g.groupby("day")[col].sum()
        t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d)))
        return pd.Series({"n": len(g), "days": len(d), "mean%": 100 * g[col].mean(), "t": t})

    out = {}
    out["reg_all_x1_gap_mkt"] = clus_reg(P, "xfwd1", ["gap", "mr"])
    out["reg_all_x2_gap_mkt"] = clus_reg(P, "xfwd2", ["gap", "mr"])
    for a in ["agitated", "calm"]:
        out["reg_" + a + "_x1"] = clus_reg(P[P.agit == a], "xfwd1", ["gap", "mr"])
    A = P[P.agit == "agitated"].copy()
    A["zq"] = pd.qcut(A["z"], 5, labels=["q1lag", "q2", "q3", "q4", "q5lead"])
    out["agit_lag_by_trend"] = A[A.zq == "q1lag"].groupby("trend").apply(lambda g: summ(g, "xfwd1"))
    out["agit_lag_by_year"] = A[A.zq == "q1lag"].groupby("year").apply(lambda g: summ(g, "xfwd1"))
    out["agit_lag_x2"] = A.groupby("zq").apply(lambda g: summ(g, "xfwd2"))
    L = A[A.z < 0].copy()
    L["lagbin"] = pd.cut(-L["z"], [0, 0.5, 1, 1.5, 2, 3, 100])
    out["agit_lag_graded"] = L.groupby("lagbin").apply(lambda g: summ(g, "xfwd1"))
    P["mzq"] = pd.qcut(P["mz"], 5, labels=["m1down", "m2", "m3", "m4", "m5up"])
    out["mkt_scaled_q_by_agit"] = P.groupby(["agit", "mzq"]).apply(lambda g: summ(g, "xfwd1"))
    M = P[P.mz < 0].copy()
    M["dropbin"] = pd.cut(-M["mz"], [0, 0.5, 1, 1.5, 2, 3, 100])
    out["mkt_fall_graded"] = M.groupby("dropbin").apply(lambda g: summ(g, "xfwd1"))
    out["mkt_fall_q1_by_year"] = P[P.mzq == "m1down"].groupby("year").apply(lambda g: summ(g, "xfwd1"))
    return out
