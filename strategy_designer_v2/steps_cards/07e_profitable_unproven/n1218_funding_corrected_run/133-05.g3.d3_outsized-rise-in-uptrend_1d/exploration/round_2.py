def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy().reset_index(drop=True)
            b["coin"] = c; b["win"] = w
            b["day_ret"] = b["close"] / b["close"].shift(1) - 1
            b["mad20"] = b["day_ret"].abs().rolling(20).mean()
            b["scaled"] = b["day_ret"] / b["mad20"]
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            for h in [1, 2, 3, 5, 10]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)

    def clus_slope(S, x, y):
        X = np.column_stack([np.ones(len(S)), x.values])
        beta, *_ = np.linalg.lstsq(X, y.values, rcond=None)
        e = y.values - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, idx in S.groupby("timestamp").indices.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        G = S["timestamp"].nunique()
        V = XtXi @ meat @ XtXi * G / max(G - 1, 1)
        return beta[1], beta[1] / np.sqrt(V[1, 1])

    def daymean_t(S, y):
        dm = y.groupby(S["timestamp"]).sum()
        return dm.mean() / (dm.std(ddof=1) / np.sqrt(len(dm))), len(dm)

    res = []
    for h in [1, 2, 3, 5, 10]:
        grid = B[B["pos"] % h == 0]
        allf = grid.groupby("coin")[f"f{h}"].mean()
        for trend in ["rising", "choppy", "falling", "unknown", "ALL"]:
            for nm, cond in [("up_r20pos", (B["r20"] > 0) & (B["day_ret"] > 0)),
                             ("down_r20pos", (B["r20"] > 0) & (B["day_ret"] < 0)),
                             ("up_r20neg", (B["r20"] <= 0) & (B["day_ret"] > 0))]:
                m = cond & (B["pos"] % h == 0)
                if trend != "ALL":
                    m = m & (B["regime_trend"] == trend)
                S = B[m].dropna(subset=[f"f{h}", "scaled"])
                if len(S) < 40:
                    continue
                y = S[f"f{h}"] - S["coin"].map(allf)
                x = S["scaled"].clip(-5, 5)
                sl, t = clus_slope(S, x, y)
                tm, nd = daymean_t(S, y)
                res.append({"h": h, "trend": trend, "cond": nm, "n": len(S), "days": nd,
                            "slope": sl, "t_cl": t, "excess_pct": y.mean() * 100, "t_mean": tm})
    out["slopes"] = pd.DataFrame(res).round(4).sort_values(["cond", "h", "trend"]).reset_index(drop=True)

    # top tercile of scaled up days in r20>0 vs rest, 5d, by year
    S = B[(B["r20"] > 0) & (B["day_ret"] > 0) & (B["pos"] % 5 == 0)].dropna(subset=["f5", "scaled"])
    allf5 = B[B["pos"] % 5 == 0].groupby("coin")["f5"].mean()
    S = S.assign(y=S["f5"] - S["coin"].map(allf5))
    S["terc"] = pd.qcut(S["scaled"], 3, labels=["low", "mid", "high"])
    out["terciles_5d"] = S.groupby("terc").agg(n=("y", "size"), excess_pct=("y", lambda v: v.mean() * 100),
                                               median_pct=("y", lambda v: v.median() * 100)).round(3)
    out["high_by_year"] = S[S["terc"] == "high"].groupby("year").agg(n=("y", "size"),
                                                                    excess_pct=("y", lambda v: v.mean() * 100)).round(3)
    return out
