def explore(data):
    import pandas as pd, numpy as np
    out = {}
    raw = "debug_info.components.down_share.last_history_value"
    post = "debug_info.components.down_share.post_pipeline_value"
    rows = []
    grid = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            up = (b["close"].diff() > 0).astype(float)
            up_share_c = up.rolling(20).mean() - 0.5
            m = b["regime_trend"] == "falling"
            r = pd.DataFrame({
                "raw": pd.to_numeric(b[raw], errors="coerce"),
                "post": pd.to_numeric(b[post], errors="coerce"),
                "fc": b["forecast"],
                "upc": up_share_c,
                "falling": m,
                "coin": coin, "w": w})
            rows.append(r[m])
            # non-overlapping 10-bar grid, falling, down majority
            idx = np.arange(0, len(b), 10)
            fwd = b["close"].shift(-10) / b["close"] - 1
            gg = pd.DataFrame({"falling": m.iloc[idx].values,
                               "upc": up_share_c.iloc[idx].values,
                               "fwd": fwd.iloc[idx].values,
                               "coin": coin, "w": w,
                               "year": pd.to_datetime(b["timestamp"].iloc[idx]).dt.year.values})
            grid.append(gg)
    a = pd.concat(rows)
    out["raw_describe"] = a["raw"].describe()
    out["post_describe"] = a["post"].describe()
    out["post_nonzero_share"] = float((a["post"].fillna(0) != 0).mean())
    out["post_negative_share"] = float((a["post"] < 0).mean())
    out["corr_raw_vs_recomputed_upc"] = float(a[["raw", "upc"]].dropna().corr().iloc[0, 1])
    out["raw_sign_vs_upc_sign"] = pd.crosstab(np.sign(a["raw"]).astype(str), np.sign(a["upc"]).astype(str))
    G = pd.concat(grid)
    G = G[G["falling"]]
    G = G.dropna(subset=["upc", "fwd"])
    cases = G[G["upc"] < 0]
    out["grid_falling_cases_total"] = len(G)
    out["grid_cases_down_majority"] = len(cases)
    out["cases_per_coin"] = cases.groupby("coin").size()
    out["cases_per_year"] = cases.groupby("year").size()
    out["cases_fwd_mean_std"] = pd.Series({"mean": cases["fwd"].mean(), "std": cases["fwd"].std(),
                                           "corr_upc_fwd": cases[["upc", "fwd"]].corr().iloc[0, 1]})
    return out
