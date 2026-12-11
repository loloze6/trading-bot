def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        cr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "dist30": (c / c.rolling(30).mean() - 1) / sd30,
                "dist10": (c / c.rolling(10).mean() - 1) / sd30,
                "rngpos20": (c - b["low"].rolling(20).min()) / (b["high"].rolling(20).max() - b["low"].rolling(20).min()),
                "z10": (c / c.shift(10) - 1) / (sd30 * np.sqrt(10)),
                "z20": (c / c.shift(20) - 1) / (sd30 * np.sqrt(20)),
                "f5": c.shift(-5) / c - 1,
                "f10": c.shift(-10) / c - 1,
                "reg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "pos": np.arange(len(b)),
            })
            cr.append(f)
        cf = pd.concat(cr)
        g5 = cf[cf["pos"] % 5 == 0]; g10 = cf[cf["pos"] % 10 == 0]
        cf["d5"] = g5["f5"].mean(); cf["d10"] = g10["f10"].mean()
        rows.append(cf)
    A = pd.concat(rows)
    A["ex5"] = A["f5"] - A["d5"]; A["ex10"] = A["f10"] - A["d10"]
    out = {}
    def clus_t(d, x, y):
        d = d.dropna(subset=[x, y])
        X = d[x].clip(d[x].quantile(.01), d[x].quantile(.99)).values
        Y = d[y].values
        Xm = np.column_stack([np.ones(len(X)), X])
        beta = np.linalg.lstsq(Xm, Y, rcond=None)[0]
        e = Y - Xm @ beta
        XtXi = np.linalg.inv(Xm.T @ Xm)
        meat = np.zeros((2, 2))
        for _, idx in d.groupby("day").indices.items():
            s = Xm[idx].T @ e[idx]
            meat += np.outer(s, s)
        G = d["day"].nunique(); N = len(d)
        V = XtXi @ meat @ XtXi * G / (G - 1) * (N - 1) / (N - 2)
        return beta[1] / np.sqrt(V[1, 1]), N, G
    res = []
    for H, y in [(5, "ex5"), (10, "ex10")]:
        S = A[(A["pos"] % H == 0) & A["reg"]]
        for ft in ["dist30", "dist10", "rngpos20", "z10", "z20"]:
            t, N, G = clus_t(S, ft, y)
            d = S.dropna(subset=[ft, y])
            q = pd.qcut(d[ft].rank(method="first"), 5, labels=False)
            low = d[q == 0][y]
            # short-direction excess in bottom quintile, day-summed t
            ds = (-low).groupby(d[q == 0]["day"]).sum()
            res.append({"H": H, "feat": ft, "N": N, "days": G, "t_slope_clus": t,
                        "q1_ex": low.mean(), "q1_n": len(low),
                        "q1_short_t_day": ds.mean() / (ds.std() / np.sqrt(len(ds))),
                        "q5_ex": d[q == 4][y].mean()})
    out["rising_calm_clustered"] = pd.DataFrame(res)
    S = A[(A["pos"] % 5 == 0) & A["reg"]].dropna(subset=["dist30", "ex5"])
    S["neg"] = S["dist30"] < 0
    out["dist30_sign_by_year"] = S.groupby(["year", "neg"])["ex5"].agg(["mean", "count"]).unstack()
    out["dist30_neg_by_coin"] = S[S["neg"]].groupby("coin")["ex5"].agg(["mean", "count"])
    S["half"] = np.where(S["year"] <= 2020, "early", "late")
    hs = []
    for h, d in S.groupby("half"):
        t, N, G = clus_t(d, "dist30", "ex5")
        hs.append({"half": h, "N": N, "t": t})
    out["dist30_halves"] = pd.DataFrame(hs)
    # contrast: other regimes, dist30 clustered
    O = A[(A["pos"] % 5 == 0) & ~A["reg"]]
    out["other_regimes_dist30_t"] = clus_t(O, "dist30", "ex5")[0]
    return out
