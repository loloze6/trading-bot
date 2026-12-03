def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    coinmean = {}
    for coin, ws in data["bars"].items():
        allg = []
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            fwd = c.shift(-H) / c - 1
            g = fwd.iloc[::H]
            allg.append(g.dropna())
        coinmean[coin] = pd.concat(allg).mean() if allg else np.nan
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float); op = b["open"].astype(float)
            d = pd.DataFrame({
                "coin": coin, "w": w,
                "fwd3": c.shift(-H) / c - 1,
                "fwd1": c.shift(-1) / c - 1,
                "r1": c / c.shift(1) - 1,
                "r3": c / c.shift(3) - 1,
                "r7": c / c.shift(7) - 1,
                "r14": c / c.shift(14) - 1,
                "r30": c / c.shift(30) - 1,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "rng": (hi - lo) / c,
                "body": (c - op) / c,
                "dd30": c / c.rolling(30).max() - 1,
                "upup": (c > c.shift(1)).astype(float).rolling(5).sum(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fc": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm"),
                "pos": np.arange(len(b)),
            })
            vol20 = d["r1"].rolling(20).std()
            d["rngz"] = d["rng"] / d["rng"].rolling(20).mean()
            d["r1z"] = d["r1"] / vol20
            d["vol20"] = vol20
            d["volratio"] = vol20 / d["r1"].rolling(60).std()
            d["ex3"] = d["fwd3"] - coinmean[coin]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    F = D[D["fc"] & (D["pos"] % H == 0)].dropna(subset=["fwd3"])
    out = {}
    out["n_fc_grid"] = len(F)
    out["fc mean ex3 (short-signed)"] = float(-F["ex3"].mean())
    res = []
    for f in ["r1", "r1z", "r3", "r7", "r14", "r30", "clv", "rng", "rngz", "body", "dd30", "upup", "vol20", "volratio"]:
        G = F.dropna(subset=[f])
        q = pd.qcut(G[f].rank(method="first"), 5, labels=False)
        m = G.groupby(q)["ex3"].mean()
        lo_, hi_ = G[q == 0]["ex3"], G[q == 4]["ex3"]
        t = stats.ttest_ind(hi_, lo_, equal_var=False).statistic
        rho, p = stats.spearmanr(G[f], G["ex3"])
        res.append([f, len(G)] + list(np.round(m.values * 100, 2)) + [round(t, 2), round(rho, 3)])
    out["quintiles ex3 % (q0..q4), t q4-q0, spearman"] = pd.DataFrame(res, columns=["feat", "n", "q0", "q1", "q2", "q3", "q4", "t", "rho"])
    out["by weekday ex3 %"] = F.groupby("wd")["ex3"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100)
    out["by window ex3 %"] = F.groupby("w")["ex3"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100)
    # all-regime comparison for r14
    A = D[(D["pos"] % H == 0)].dropna(subset=["fwd3", "r14"])
    A = A.assign(reg=np.where(A["fc"], "fc", "other"))
    out["r14 spearman by fc/other"] = A.groupby("reg").apply(lambda g: pd.Series({"rho": stats.spearmanr(g["r14"], g["ex3"])[0], "n": len(g)}))
    # 1-day fwd on all fc bars by r1 sign / up day (pause)
    F1 = D[D["fc"]].dropna(subset=["fwd1", "r1"])
    out["fc fwd1 % by r1 quintile"] = F1.groupby(pd.qcut(F1["r1"].rank(method="first"), 5, labels=False))["fwd1"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100)
    return out
