def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 30: continue
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = (h - l).replace(0, np.nan)
            r1 = c / c.shift(1) - 1
            sd = r1.rolling(20, min_periods=10).std()
            hh20 = h.rolling(20, min_periods=10).max(); ll20 = l.rolling(20, min_periods=10).min()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "clv": (2*c - h - l) / rng,
                "ret1": r1, "z1": r1 / sd,
                "ret3": c / c.shift(3) - 1, "z3": (c / c.shift(3) - 1) / (sd*np.sqrt(3)),
                "pos20": (2*c - hh20 - ll20) / (hh20 - ll20).replace(0, np.nan),
                "dist20": (c / c.rolling(20, min_periods=10).mean() - 1) / sd,
                "f1": c.shift(-1) / c - 1, "f2": c.shift(-2) / c - 1, "f3": c.shift(-3) / c - 1,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str),
                "alloc": b["postRebalance_current_allocation"],
                "bv": b["postRebalance_total_value"],
            })
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    for hh in [1, 2, 3]:
        g = A[A["pos"] % hh == 0]
        d = g.groupby("coin")[f"f{hh}"].mean()
        A[f"x{hh}"] = A[f"f{hh}"] - A["coin"].map(d)
        A[f"g{hh}"] = (A["pos"] % hh == 0)
    A["upz"] = A["z1"].clip(lower=0)
    A["hiup"] = A["upz"] * A["clv"].clip(lower=0)
    A["up3"] = A["z3"].clip(lower=0)
    A["top20"] = A["pos20"].clip(lower=0)
    A["dist_up"] = A["dist20"].clip(lower=0)

    def slope(df, xcol, hh):
        s = df[df[f"g{hh}"]].dropna(subset=[xcol, f"x{hh}"])
        s = s[s[xcol] > 0]
        if len(s) < 20: return [len(s), np.nan, np.nan, np.nan]
        x = s[xcol].values; y = s[f"x{hh}"].values
        X = np.column_stack([np.ones(len(x)), x])
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        sc = pd.DataFrame(X * e[:, None]).groupby(s["day"].values).sum().values
        G = len(sc)
        V = XtXi @ (sc.T @ sc) @ XtXi * G / (G - 1)
        return [len(s), G, 100*beta[1], beta[1] / np.sqrt(V[1, 1])]

    out = {}
    for regname in ["choppy_agitated", "choppy_calm"]:
        R = A[A["reg"] == regname]
        res = {}
        for xc in ["upz", "hiup", "up3", "top20", "dist_up"]:
            for hh in [1, 2, 3]:
                res[f"{xc} h{hh}"] = slope(R, xc, hh)
        out[f"{regname} slopes (n, days, slope%, t)"] = pd.DataFrame(res, index=["n", "days", "slope%", "t"]).T
    R = A[A["reg"] == "choppy_agitated"].copy()
    U = R[R["z1"] > 0].copy()
    U["zq"] = pd.qcut(U["z1"], 4, labels=["z1q1", "z1q2", "z1q3", "z1q4"])
    def summ(df, hh, by):
        s = df[df[f"g{hh}"]].dropna(subset=[f"x{hh}"])
        return s.groupby(by)[f"x{hh}"].agg(n="count", mean=lambda v: 100*v.mean(),
                                           t=lambda v: v.mean()/(v.std(ddof=1)/np.sqrt(len(v))))
    out["CA up days by z1 quartile x1"] = summ(U, 1, "zq")
    out["CA up days by z1 quartile x2"] = summ(U, 2, "zq")
    R["pq"] = pd.qcut(R["pos20"], 4, labels=["p1", "p2", "p3", "p4"])
    out["CA by 20d range position x1"] = summ(R, 1, "pq")
    out["CA by 20d range position x3"] = summ(R, 3, "pq")
    U["yrq"] = U["yr"]
    top = U[U["zq"] == "z1q4"]
    out["CA top z1 quartile by year x1"] = summ(top, 1, "yrq")
    out["CA top z1 quartile by coin x1"] = summ(top, 1, "coin")
    # book: worst / best coin-days context
    act = R[R["alloc"] != 0].copy()
    act["pnl"] = act["alloc"] * act["f1"]
    act["pq"] = pd.qcut(act["pnl"], 5, labels=["worst", "p2", "p3", "p4", "best"])
    out["book coin-days by pnl quintile: context"] = act.groupby("pq")[["clv", "z1", "pos20", "pnl"]].mean()
    return out
