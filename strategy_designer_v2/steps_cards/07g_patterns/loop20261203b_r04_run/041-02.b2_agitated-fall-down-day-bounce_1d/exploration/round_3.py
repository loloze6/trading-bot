def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            c = b["close"]; h = b["high"]; l = b["low"]
            mr = (h - l).rolling(30, min_periods=20).mean()
            b["fall_r"] = (-(c - c.shift(1))).clip(lower=0) / mr
            b["clv"] = (c - l) / (h - l).replace(0, np.nan)
            for hz in (1, 2, 3, 4, 5):
                b[f"f{hz}"] = c.shift(-hz) / c - 1
            b["d2only"] = c.shift(-2) / c.shift(-1) - 1
            b["d3only"] = c.shift(-3) / c.shift(-2) - 1
            b["pos"] = np.arange(len(b)); b["coin"] = coin
            b["day"] = b["ts"].dt.floor("D"); b["yr"] = b["ts"].dt.year; b["wd"] = b["ts"].dt.weekday
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["fc"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            b["ch"] = b["regime_trend"] == "choppy"
            b["ri"] = b["regime_trend"] == "rising"
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    drift = {hz: B[B["pos"] % hz == 0].groupby("coin")[f"f{hz}"].mean() for hz in (1, 2, 3, 4, 5)}
    for hz in drift:
        B[f"x{hz}"] = B[f"f{hz}"] - B["coin"].map(drift[hz])
    d1 = drift[1]
    B["x2only"] = B["d2only"] - B["coin"].map(d1); B["x3only"] = B["d3only"] - B["coin"].map(d1)

    def cs(G, var, y):
        G = G.dropna(subset=[var, y])
        if len(G) < 10: return pd.Series({"n": len(G), "days": np.nan, "slope": np.nan, "t": np.nan})
        X = np.column_stack([np.ones(len(G)), G[var].values]); yy = G[y].values
        beta = np.linalg.lstsq(X, yy, rcond=None)[0]; e = yy - X @ beta
        XtX = np.linalg.inv(X.T @ X); meat = np.zeros((2, 2))
        for d, idx in G.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        V = XtX @ meat @ XtX
        return pd.Series({"n": len(G), "days": G["day"].nunique(), "slope": beta[1], "t": beta[1] / np.sqrt(V[1, 1])})
    out = {}
    D = B[B["fa"] & (B["fall_r"] > 0)]
    res = {}
    for hz in (2, 3, 4, 5):
        for off in range(hz):
            res[f"h{hz} off{off}"] = cs(D[D["pos"] % hz == off], "fall_r", f"x{hz}")
    out["FA fall_r slope by horizon and grid offset"] = pd.DataFrame(res).T
    res = {}
    for y in ("x1", "x2only", "x3only"):
        res[y] = cs(D, "fall_r", y)
    out["FA fall_r slope on day1, day2 alone, day3 alone (all down days)"] = pd.DataFrame(res).T
    G3 = D[D["pos"] % 3 == 0].dropna(subset=["fall_r", "x3"])
    G3 = G3.assign(q=pd.qcut(G3["fall_r"].rank(method="first"), 3, labels=False))
    out["FA h3 fall_r tercile"] = G3.groupby("q").agg(n=("x3", "size"), lo=("fall_r", "min"), hi=("fall_r", "max"), x3=("x3", "mean"), f3=("f3", "mean"))
    rr = {}
    for key, grp in list(D.groupby("coin")) + list(D.groupby("yr")):
        sps = []
        for off in range(3):
            g = grp[grp["pos"] % 3 == off].dropna(subset=["fall_r", "x3"])
            if len(g) > 5: sps.append(stats.spearmanr(g["fall_r"], g["x3"]).correlation)
        rr[str(key)] = pd.Series({"n": len(grp), "sp_h3_avgoff": np.nanmean(sps) if sps else np.nan})
    out["FA fall_r h3 by coin/year"] = pd.DataFrame(rr).T
    res = {}
    for nm, m in (("falling calm", "fc"), ("choppy", "ch"), ("rising", "ri")):
        H = B[B[m] & (B["fall_r"] > 0)]
        for hz in (1, 3):
            res[f"{nm} h{hz}"] = cs(H[H["pos"] % hz == 0], "fall_r", f"x{hz}")
    out["other regimes fall_r slope"] = pd.DataFrame(res).T
    res = {}
    for hz in (1, 3):
        res[f"clv down days h{hz}"] = cs(D[D["pos"] % hz == 0], "clv", f"x{hz}")
    out["FA down-day close location"] = pd.DataFrame(res).T
    F = B[B["fa"]]
    out["FA saturday x1 by year"] = F[F["wd"] == 5].groupby("yr")["x1"].agg(["size", "mean"])
    return out
