def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            c = b["close"]; h = b["high"]; l = b["low"]
            rng = (h - l)
            mr = rng.rolling(30, min_periods=20).mean()
            b["r1"] = c.pct_change()
            b["move_r"] = (c - c.shift(1)) / mr
            b["fall_r"] = (-(c - c.shift(1))).clip(lower=0) / mr
            b["clv"] = (c - l) / rng.replace(0, np.nan)
            b["vol_ratio"] = b["r1"].rolling(20).std() / b["r1"].rolling(90, min_periods=60).std()
            b["vol_ratio10"] = b["r1"].rolling(10).std() / b["r1"].rolling(90, min_periods=60).std()
            b["dd60"] = c / c.rolling(60, min_periods=30).max() - 1
            for hz in (1, 2, 3, 5, 10):
                b[f"f{hz}"] = c.shift(-hz) / c - 1
            b["pos"] = np.arange(len(b)); b["coin"] = coin; b["win"] = w
            b["day"] = b["ts"].dt.floor("D"); b["yr"] = b["ts"].dt.year
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["alloc"] = b["postRebalance_current_allocation"]
            b["fc"] = b["forecast"]
            b["bookr"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    drift = {hz: B[B["pos"] % hz == 0].groupby("coin")[f"f{hz}"].mean() for hz in (1, 2, 3, 5, 10)}
    for hz in drift:
        B[f"x{hz}"] = B[f"f{hz}"] - B["coin"].map(drift[hz])
    F = B[B["fa"]].copy()
    out = {}

    def clus_slope(G, var, y):
        G = G.dropna(subset=[var, y])
        x = G[var].values; yy = G[y].values
        X = np.column_stack([np.ones(len(x)), x])
        beta = np.linalg.lstsq(X, yy, rcond=None)[0]
        e = yy - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for d, idx in G.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        V = XtX @ meat @ XtX
        nd = G["day"].nunique()
        return pd.Series({"n": len(G), "days": nd, "slope": beta[1], "t": beta[1] / np.sqrt(V[1, 1])})

    # 1) move_r and fall_r vs next-day / later; raw vs strategy forecast
    res = {}
    for hz in (1, 2, 3, 5):
        G = F[F["pos"] % hz == 0]
        res[f"move_r h{hz}"] = clus_slope(G, "move_r", f"x{hz}")
        res[f"fall_r(>0) h{hz}"] = clus_slope(G[G["fall_r"] > 0], "fall_r", f"x{hz}")
        res[f"fc(>0) h{hz}"] = clus_slope(G[G["fc"] > 0], "fc", f"x{hz}")
        res[f"clv h{hz}"] = clus_slope(G, "clv", f"x{hz}")
        res[f"vol_ratio h{hz}"] = clus_slope(G, "vol_ratio", f"x{hz}")
        res[f"vol_ratio10 h{hz}"] = clus_slope(G, "vol_ratio10", f"x{hz}")
        res[f"dd60 h{hz}"] = clus_slope(G, "dd60", f"x{hz}")
    G = F[F["pos"] % 10 == 0]
    for v in ("vol_ratio", "vol_ratio10", "dd60"):
        res[f"{v} h10"] = clus_slope(G, v, "x10")
    out["clustered slopes FA"] = pd.DataFrame(res).T

    # 2) same slopes outside FA (is it specific?)
    res2 = {}
    for name, M in {"falling calm": (B["regime_trend"] == "falling") & (B["regime_agitation"] == "calm"),
                    "rising": B["regime_trend"] == "rising", "choppy": B["regime_trend"] == "choppy"}.items():
        H = B[M]
        res2[f"{name} move_r h1"] = clus_slope(H, "move_r", "x1")
        G5 = H[H["pos"] % 5 == 0]
        res2[f"{name} vol_ratio h5"] = clus_slope(G5, "vol_ratio", "x5")
        res2[f"{name} dd60 h5"] = clus_slope(G5, "dd60", "x5")
    out["slopes other regimes"] = pd.DataFrame(res2).T

    # 3) robustness by coin and year: move_r h1, vol_ratio h5 (all 5 grid offsets averaged)
    rr = []
    for key, grp in list(F.groupby("coin")) + list(F.groupby("yr")):
        r = {"grp": str(key), "n": len(grp)}
        r["sp_move_h1"] = stats.spearmanr(grp["move_r"], grp["x1"], nan_policy="omit").correlation
        sps = []
        for off in range(5):
            g = grp[grp["pos"] % 5 == off]
            if g["vol_ratio"].notna().sum() > 5:
                sps.append(stats.spearmanr(g["vol_ratio"], g["x5"], nan_policy="omit").correlation)
        r["sp_vr_h5_avgoff"] = np.nanmean(sps) if sps else np.nan
        sps = []
        for off in range(5):
            g = grp[grp["pos"] % 5 == off]
            if g["dd60"].notna().sum() > 5:
                sps.append(stats.spearmanr(g["dd60"], g["x5"], nan_policy="omit").correlation)
        r["sp_dd_h5_avgoff"] = np.nanmean(sps) if sps else np.nan
        rr.append(r)
    out["robust by coin/year"] = pd.DataFrame(rr).set_index("grp")

    # 4) vol_ratio quintiles with all offsets of h5 (independent n per offset ~91)
    tabs = []
    for off in range(5):
        g = F[F["pos"] % 5 == off].dropna(subset=["vol_ratio", "x5"])
        g = g.assign(q=pd.qcut(g["vol_ratio"].rank(method="first"), 3, labels=False))
        tabs.append(g.groupby("q")["x5"].mean())
    out["vol_ratio tercile x5 by grid offset"] = pd.concat(tabs, axis=1)

    # 5) book: by move_r quintile of signal day, next-day book return & coin return when long
    L = F[(F["alloc"] > 0)].dropna(subset=["move_r"])
    L = L.assign(q=pd.qcut(L["move_r"].rank(method="first"), 5, labels=False))
    out["book long days by move_r q"] = L.groupby("q").agg(n=("bookr", "size"), lo=("move_r", "min"),
                                                           hi=("move_r", "max"), bookr=("bookr", "mean"),
                                                           coin=("f1", "mean"), alloc=("alloc", "mean"))
    out["share FA days long / corr fc-move_r"] = pd.Series({
        "share_long": (F["alloc"] > 0).mean(),
        "corr_fc_fallr": F.loc[F["fall_r"] > 0, ["fc", "fall_r"]].corr().iloc[0, 1]})
    return out
