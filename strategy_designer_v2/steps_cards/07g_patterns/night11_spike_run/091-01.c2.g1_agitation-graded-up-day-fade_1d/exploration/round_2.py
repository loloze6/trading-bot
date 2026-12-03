def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "pos": np.arange(len(b)), "r": r, "z": r / sd,
                "t60": c / c.shift(60) - 1,
                "f1": c.shift(-1) / c - 1, "f2": c.shift(-2) / c - 1,
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
                "rng": (b["high"] - b["low"]) / c,
            })
            d["yr"] = d["day"].dt.year
            d["sd"] = sd
            d["rngz"] = d["rng"] / sd
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["u1"] = D["f1"] - D["coin"].map(D.groupby("coin")["f1"].mean())
    g2 = D[D["pos"] % 2 == 0]
    D["u2"] = D["f2"] - D["coin"].map(g2.groupby("coin")["f2"].mean())

    def tc(s, days):
        x = pd.DataFrame({"v": s, "d": days}).dropna()
        n = len(x)
        if n < 5: return np.nan, np.nan, n
        m = x["v"].mean()
        p = (x["v"] - m).groupby(x["d"]).sum()
        se = np.sqrt((p ** 2).sum()) / n
        return m, m / se, n

    def tab(sub, col, by):
        out = []
        for k, g in sub.groupby(by, observed=True):
            m, t, n = tc(g[col], g["day"])
            out.append({"grp": str(k), "mean_%": m * 100, "t": t, "n": n})
        return pd.DataFrame(out)

    D["prof"] = np.where(D["t60"] < -0.10, "fall", np.where(D["t60"] > 0.10, "rise", "chop"))
    # small-move reversal: signed bet = -sign(z) on |z|<1
    S = D[(D["z"].abs() < 1) & (D["z"] != 0)].copy()
    S["rev1"] = -np.sign(S["z"]) * S["u1"]
    S["rev2"] = -np.sign(S["z"]) * S["u2"]
    S["az"] = pd.cut(S["z"].abs(), [0, 0.3, 0.6, 1.0])
    S["side"] = np.where(S["z"] > 0, "up", "down")
    L = D[D["z"].abs() >= 1].copy()
    L["rev1"] = -np.sign(L["z"]) * L["u1"]
    L["az"] = pd.cut(L["z"].abs(), [1, 1.5, 2.5, 99])
    S2 = S[S["pos"] % 2 == 0]
    # book: largest gains/losses days
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; bk.append(d)
    B = pd.concat(bk, ignore_index=True)
    B["br"] = B["book_return"].astype(float)
    act = B[B["br"].abs() > 1e-9]
    q = act["br"].quantile([0.05, 0.5, 0.95])
    res = {
        "small_rev1_by_absz": tab(S, "rev1", "az"),
        "small_rev1_by_side": tab(S, "rev1", "side"),
        "small_rev1_by_prof": tab(S, "rev1", "prof"),
        "small_rev1_by_coin": tab(S, "rev1", "coin"),
        "small_rev1_by_year": tab(S, "rev1", "yr"),
        "small_rev2_grid2_by_absz": tab(S2, "rev2", "az"),
        "large_rev1_by_absz": tab(L, "rev1", "az"),
        "fall_up_small_u1_by_rngz_tercile": tab(D[(D.prof == "fall") & (D.z > 0) & (D.z < 1)], "u1",
            pd.qcut(D.loc[(D.prof == "fall") & (D.z > 0) & (D.z < 1), "rngz"], 3)),
        "book_active_day_quantiles_%": (q * 100),
        "book_share_days_active": float(len(act) / B["br"].notna().sum()),
        "short_cases_u1_by_fc_tercile": tab(D[D.alloc < 0], "u1", pd.qcut(D.loc[D.alloc < 0, "fc"], 3, duplicates="drop")),
    }
    return res
