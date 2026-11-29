def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            up = (r > 0).astype(int)
            g = (up != up.shift()).cumsum()
            ustreak = up.groupby(g).cumsum() * up
            sd = r.rolling(180, min_periods=60).std()
            vol = r.abs().rolling(180, min_periods=60).mean()
            sd30 = r.rolling(180, min_periods=60).std()
            sdlong = r.rolling(360, min_periods=180).std()
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "w": w,
                "fwd6": c.shift(-6) / c - 1,
                "r6z": (c / c.shift(6) - 1) / (sd * np.sqrt(6)),
                "r6": c / c.shift(6) - 1,
                "tr60": c / c.shift(360) - 1,
                "ustreak": ustreak,
                "rngz": ((b["high"] - b["low"]) / c) / vol,
                "agit": (sd30 > sdlong).astype(float).where(sdlong.notna()),
                "fall": (b["regime"] == "unknown").astype(int),
                "hour": ts.dt.hour,
                "day": ts.dt.floor("D"),
                "pos": np.arange(len(b)),
            })
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    G = A[A["pos"] % 6 == 0].dropna(subset=["fwd6"]).copy()
    G["ux"] = G["fwd6"] - G.groupby("coin")["fwd6"].transform("mean")
    G["prof"] = np.where(G["fall"] == 1, "falling",
                np.where(G["tr60"].isna(), "na", np.where(G["tr60"] > 0.10, "rising", "choppy")))

    def clmean(x):
        s = x.groupby("day")["ux"].agg(["sum", "count"])
        n = len(x); m = x["ux"].mean()
        dev = x.groupby("day")["ux"].apply(lambda v: (v - m).sum())
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"mean": m, "n": n, "days": len(s), "t_day": m / se if se > 0 else np.nan})

    def clslope(x, col):
        x = x.dropna(subset=[col, "ux"])
        X = np.column_stack([np.ones(len(x)), x[col].values])
        y = x["ux"].values
        XtX = np.linalg.inv(X.T @ X)
        bta = XtX @ X.T @ y
        e = y - X @ bta
        S = pd.DataFrame(X * e[:, None]).groupby(x["day"].values).sum().values
        V = XtX @ (S.T @ S) @ XtX
        return pd.Series({"slope": bta[1], "t_day": bta[1] / np.sqrt(V[1, 1]), "n": len(x)})

    out = {}
    # profile-level means
    out["mean_by_prof"] = G.groupby("prof").apply(clmean).round(5)
    # r6z quintiles by profile, day-clustered
    G["r6z_q"] = pd.qcut(G["r6z"].rank(method="first"), 5, labels=False)
    out["r6zq_by_prof"] = G.dropna(subset=["r6z_q"]).groupby(["prof", "r6z_q"]).apply(clmean).round(5)
    # slopes of ux on positive r6z (rises only) by profile
    sl = {}
    for p in ["falling", "choppy", "rising"]:
        x = G[(G.prof == p) & (G.r6z > 0)]
        sl[p + "_r6z_pos"] = clslope(x, "r6z")
        x = G[(G.prof == p) & (G.r6z < 0)]
        sl[p + "_r6z_neg"] = clslope(x, "r6z")
        x = G[(G.prof == p)]
        sl[p + "_rngz"] = clslope(x, "rngz")
    out["slopes"] = pd.DataFrame(sl).T.round(5)
    # choppy and rising split by agitation, positive r6z slope
    sl2 = {}
    for p in ["falling", "choppy", "rising"]:
        for a in [0.0, 1.0]:
            x = G[(G.prof == p) & (G.agit == a) & (G.r6z > 0)]
            if len(x) > 50:
                sl2[f"{p}_ag{int(a)}_r6zpos"] = clslope(x, "r6z")
            x = G[(G.prof == p) & (G.agit == a)]
            if len(x) > 50:
                sl2[f"{p}_ag{int(a)}_mean"] = clmean(x).rename({"mean": "slope"})[["slope", "t_day", "n"]]
    out["by_agit"] = pd.DataFrame(sl2).T.round(5)
    # falling: rise in 6 bars, split by whether unbroken (streak>=6 bars impossible mostly) -> by up-bar share
    F = G[(G.prof == "falling") & (G.r6z > 0)].copy()
    F["us_b"] = F["ustreak"].clip(upper=4)
    out["falling_rise_by_streak"] = F.groupby("us_b").apply(clmean).round(5)
    # hour effect day clustered, 1-bar
    A["fwd1"] = A.groupby(["coin", "w"])["pos"].transform(lambda s: s)  # placeholder
    return out
