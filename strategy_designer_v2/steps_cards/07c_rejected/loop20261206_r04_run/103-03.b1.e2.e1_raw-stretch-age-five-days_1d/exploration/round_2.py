def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            inreg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            col = "debug_info.components.stretch_age.last_history_value"
            if col in b.columns:
                raw = pd.to_numeric(b[col], errors="coerce").values
            else:
                comp = b.get("debug_info.components")
                raw = np.full(n, np.nan)
                if comp is not None:
                    for i, v in enumerate(comp):
                        try:
                            d = v if isinstance(v, dict) else eval(str(v), {"nan": np.nan, "None": None, "inf": np.inf})
                            raw[i] = float(d["stretch_age"]["last_history_value"])
                        except Exception:
                            pass
            age = np.zeros(n, dtype=int)
            for i in range(n):
                age[i] = (age[i-1] + 1) if (inreg[i] and i > 0) else (1 if inreg[i] else 0)
            # days since 20-day low (close)
            sl = np.full(n, np.nan)
            for i in range(19, n):
                seg = c[i-19:i+1]
                sl[i] = 19 - int(np.argmin(seg))
            peak = pd.Series(c).cummax().values
            for i in range(n):
                rows.append({"coin": coin, "w": w, "i": i, "inreg": inreg[i], "age": age[i], "raw": raw[i],
                             "first": inreg[i] and (i == 0 or not inreg[i-1]) , "starts_at_0": inreg[0],
                             "since_low": sl[i], "dd": c[i]/peak[i]-1,
                             "f5": c[i+5]/c[i]-1 if i+5 < n else np.nan,
                             "f10": c[i+10]/c[i]-1 if i+10 < n else np.nan,
                             "ts": b["timestamp"].iloc[i]})
    df = pd.DataFrame(rows)
    out = {}
    for h in (5, 10):
        g = df[df["i"] % h == 0]
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(g.groupby("coin")[f"f{h}"].mean())
    reg = df[df["inreg"]].copy()
    reg["day"] = pd.to_datetime(reg["ts"]).dt.floor("D")
    out["raw_vs_myage"] = pd.DataFrame({"n_raw_present": [reg["raw"].notna().sum()], "n_reg": [len(reg)],
        "corr": [reg[["raw", "age"]].dropna().corr().iloc[0, 1]],
        "mean_raw_minus_age": [(reg["raw"] - reg["age"]).mean()],
        "share_equal": [((reg["raw"] - reg["age"]).abs() < 0.5).mean()],
        "share_stretch_cut_by_window_start": [reg["starts_at_0"].mean()]})
    g5 = reg[reg["i"] % 5 == 0].dropna(subset=["x5"]).copy()
    def clus_t(g, xcol, ycol):
        g = g.dropna(subset=[xcol, ycol])
        X = np.column_stack([np.ones(len(g)), g[xcol].values]); y = g[ycol].values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = pd.DataFrame(X * e[:, None]).groupby(g["day"].values).sum().values
        G = len(S); V = XtXi @ (S.T @ S) @ XtXi * G / (G - 1)
        return beta[1], beta[1] / np.sqrt(V[1, 1]), len(g), G
    res = []
    for name in ("age", "raw", "since_low", "dd"):
        s, t, n, G = clus_t(g5, name, "x5")
        res.append({"var": name, "slope": s, "t_clustered": t, "n": n, "days": G})
    out["slopes_x5"] = pd.DataFrame(res)
    # age controlling depth and since_low
    gg = g5.dropna(subset=["since_low", "dd", "age"])
    X = np.column_stack([np.ones(len(gg)), gg["age"], gg["dd"], gg["since_low"]])
    beta, *_ = np.linalg.lstsq(X, gg["x5"].values, rcond=None)
    e = gg["x5"].values - X @ beta
    V = np.linalg.inv(X.T @ X) * (e @ e) / (len(gg) - 4)
    out["multi_x5"] = pd.DataFrame({"coef": beta, "t": beta / np.sqrt(np.diag(V))}, index=["c", "age", "dd", "since_low"])
    # per coin slope on age
    pc = []
    for coin, g in g5.groupby("coin"):
        if len(g) > 4:
            r = stats.linregress(g["age"], g["x5"]); pc.append({"coin": coin, "n": len(g), "slope": r.slope, "t": r.slope / r.stderr})
    out["per_coin_age"] = pd.DataFrame(pc)
    # stretches not cut at window start
    gn = g5[~g5["starts_at_0"]]
    s, t, n, G = clus_t(gn, "age", "x5")
    out["age_uncut_stretches"] = pd.DataFrame({"slope": [s], "t": [t], "n": [n], "days": [G]})
    med = g5["age"].median()
    a, b2 = g5[g5["age"] > med]["x5"], g5[g5["age"] <= med]["x5"]
    out["old_minus_young"] = pd.DataFrame({"median_age": [med], "old_mean": [a.mean()], "young_mean": [b2.mean()],
        "welch_t": [stats.ttest_ind(a, b2, equal_var=False).statistic], "n_old": [len(a)], "n_young": [len(b2)]})
    g5["rawb"] = pd.cut(g5["raw"], [0, 20, 40, 80, 150, 400])
    out["raw_bucket_x5"] = g5.groupby("rawb", observed=True)["x5"].agg(["count", "mean", "median"])
    return out
