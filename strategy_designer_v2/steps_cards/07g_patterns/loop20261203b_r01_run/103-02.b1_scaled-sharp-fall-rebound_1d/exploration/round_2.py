def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            vol = r1.rolling(90, min_periods=20).std()
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "w": w,
                "z": r1 / vol,
                "nxt": c.shift(-1) / c - 1,
                "vol": vol,
                "rng": (b["high"] - b["low"]) / c / vol,
                "r5": c / c.shift(5) - 1,
                "r3": c / c.shift(3) - 1,
                "r10": c / c.shift(10) - 1,
                "wd": ts.dt.weekday,
                "yr": ts.dt.year,
                "dayk": ts.dt.floor("D").astype("int64"),
                "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "pos": b["postRebalance_current_allocation"],
            })
            d["r5z"] = d["r5"] / (vol * np.sqrt(5))
            d["r3z"] = d["r3"] / (vol * np.sqrt(3))
            d["r10z"] = d["r10"] / (vol * np.sqrt(10))
            d["prev4z"] = (c.shift(1) / c.shift(5) - 1) / (vol * 2)
            d["bookg"] = d["pos"] * d["nxt"]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D.groupby("coin")["nxt"].mean()
    D["ex"] = D["nxt"] - D["coin"].map(drift)
    A = D[D["ca"] & D["nxt"].notna() & D["z"].notna()].copy()
    dn = A[A["z"] < 0].copy()

    def clus_slope(df, xcol, ycol="ex"):
        df = df[[xcol, ycol, "dayk"]].dropna()
        x = df[xcol].values; y = df[ycol].values
        X = np.column_stack([np.ones(len(x)), x])
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = pd.DataFrame(X * e[:, None]).groupby(df["dayk"].values).sum().values
        V = XtXi @ (S.T @ S) @ XtXi
        G = S.shape[0]; n = len(x)
        V *= G / (G - 1) * (n - 1) / (n - 2)
        return pd.Series({"n": n, "days": G, "slope": beta[1], "t": beta[1] / np.sqrt(V[1, 1])})

    out = {}
    out["dn_slope_on_neg_prev4z"] = clus_slope(dn.assign(x=-dn["prev4z"]), "x")
    out["dn_slope_on_neg_r5z"] = clus_slope(dn.assign(x=-dn["r5z"]), "x")
    out["dn_slope_on_neg_r3z"] = clus_slope(dn.assign(x=-dn["r3z"]), "x")
    out["dn_slope_on_neg_r10z"] = clus_slope(dn.assign(x=-dn["r10z"]), "x")
    out["dn_slope_on_neg_z"] = clus_slope(dn.assign(x=-dn["z"]), "x")
    out["all_slope_on_neg_r5z"] = clus_slope(A.assign(x=-A["r5z"]), "x")
    out["all_slope_on_neg_r3z"] = clus_slope(A.assign(x=-A["r3z"]), "x")
    # multi: z and prev4z together on down days
    m = dn[["z", "prev4z", "ex", "dayk"]].dropna()
    X = np.column_stack([np.ones(len(m)), -m["z"], -m["prev4z"]])
    beta = np.linalg.lstsq(X, m["ex"].values, rcond=None)[0]
    e = m["ex"].values - X @ beta
    XtXi = np.linalg.inv(X.T @ X)
    S = pd.DataFrame(X * e[:, None]).groupby(m["dayk"].values).sum().values
    V = XtXi @ (S.T @ S) @ XtXi
    out["dn_multi_z_prev4z"] = pd.DataFrame({"beta": beta, "t": beta / np.sqrt(np.diag(V))},
                                            index=["const", "neg_z", "neg_prev4z"])
    # r5z quartiles on down days by year and by coin
    dn["q"] = pd.qcut(dn["r5z"], 4, labels=["q1low", "q2", "q3", "q4high"])
    out["dn_r5q_by_year"] = dn.pivot_table(index="yr", columns="q", values="ex", aggfunc="mean", observed=True) * 100
    out["dn_r5q_by_coin"] = dn.pivot_table(index="coin", columns="q", values="ex", aggfunc="mean", observed=True) * 100
    out["dn_r5q_median%"] = dn.groupby("q", observed=True)["ex"].median() * 100
    # weekday robustness
    out["dn_wd_median%"] = dn.groupby("wd")["ex"].median() * 100
    out["dn_wd1_by_year"] = dn[dn["wd"] == 1].groupby("yr")["ex"].agg(["count", "mean"])
    out["dn_wd1_share_pos"] = (dn[dn["wd"] == 1]["ex"] > 0).mean()
    out["dn_wd1_top3_share_of_sum"] = dn[dn["wd"] == 1]["ex"].nlargest(3).sum() / dn[dn["wd"] == 1]["ex"].sum()
    # range graded slope on down days
    out["dn_slope_on_rng"] = clus_slope(dn, "rng")
    # book: largest gains/losses context
    B = A[A["pos"] > 0].copy()
    B["gq"] = pd.qcut(B["bookg"], 5, labels=["worst", "g2", "g3", "g4", "best"])
    out["book_by_gain_quintile"] = B.groupby("gq", observed=True)[["z", "r5z", "prev4z", "rng", "pos"]].mean()
    out["book_gain_by_r5q"] = B.assign(q=pd.qcut(B["r5z"], 4)).groupby("q", observed=True)["bookg"].agg(["count", "mean"])
    return out
