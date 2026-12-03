def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); o = b["open"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l).replace(0, np.nan)
            r1 = c.pct_change()
            vol = r1.rolling(30, min_periods=10).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "loc": (c - l) / rng, "upsh": (h - np.maximum(o, c)) / rng,
                "r1": r1, "z": r1 / vol, "rngz": (h - l) / c / vol,
                "cc": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm"),
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            for H in (1, 2, 3):
                df[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    for H in (1, 2, 3):
        g = A[A["pos"] % H == 0]
        A[f"x{H}"] = A[f"f{H}"] - A["coin"].map(g.groupby("coin")[f"f{H}"].mean())
    def pooled(df, col):
        d = df.dropna(subset=[col])
        if len(d) < 3: return pd.Series({"n": len(d), "days": d["day"].nunique(), "mean%": np.nan, "t": np.nan})
        m = d[col].mean(); dev = (d[col] - m).groupby(d["day"]).sum()
        N = len(dev); se = np.sqrt((dev ** 2).sum() * N / (N - 1)) / len(d)
        return pd.Series({"n": len(d), "days": N, "mean%": 100 * m, "t": m / se})
    out = {}
    A["sx2"] = -A["x2"]; A["sx1"] = -A["x1"]; A["sx3"] = -A["x3"]
    # verdict measure on explore half: forecast<0 cases on 2-grid
    cases = A[(A["fc"] < 0) & (A["pos"] % 2 == 0)]
    out["verdict_measure_explore"] = pooled(cases, "sx2")
    upcc = A[(A["r1"] > 0) & A["cc"]]
    out["upcc_all_bars_overlap_sx2_info"] = pooled(upcc, "sx2")
    g = upcc[upcc["pos"] % 2 == 0].copy()
    out["upcc_grid2_by_coin"] = g.groupby("coin").apply(lambda d: pooled(d, "sx2"))
    out["upcc_grid2_by_win"] = g.groupby("win").apply(lambda d: pooled(d, "sx2"))
    out["upcc_grid2_by_year"] = g.groupby("year").apply(lambda d: pooled(d, "sx2"))
    # raw loc halves vs forecast halves
    g["loc_hi"] = g["loc"] > g["loc"].median()
    out["upcc_by_raw_loc_half"] = g.groupby("loc_hi").apply(lambda d: pooled(d, "sx2"))
    gf = g[g["fc"] < 0].copy()
    gf["fc_hi"] = gf["fc"].abs() > gf["fc"].abs().median()
    out["upcc_by_forecast_half"] = gf.groupby("fc_hi").apply(lambda d: pooled(d, "sx2"))
    out["corr_fc_rawloc"] = float(gf["fc"].corr(gf["loc"]))
    # shadow bands
    g["sh"] = pd.cut(g["upsh"], [-0.01, 0.1, 0.3, 1.01], labels=["<0.1", "0.1-0.3", ">0.3"])
    out["upcc_by_upper_shadow"] = g.groupby("sh").apply(lambda d: pooled(d, "sx2"))
    # product grade: loc * z tercile
    g["score"] = g["loc"] * g["z"].clip(lower=0)
    g["sq"] = pd.qcut(g["score"], 3, labels=False, duplicates="drop")
    out["upcc_by_loc_x_z_tercile"] = g.groupby("sq").apply(lambda d: pooled(d, "sx2"))
    # rising close (cc all days) graded by loc only, any day
    a = A[A["cc"] & (A["pos"] % 2 == 0)].copy()
    a["lq"] = pd.qcut(a["loc"], 4, labels=False)
    out["cc_all_days_sx2_by_loc_q"] = a.groupby("lq").apply(lambda d: pooled(d, "sx2"))
    # book: position held on upcc days, mean gain next bar
    hold = A[A["cc"]]
    out["share_cc_bars_short"] = float((hold["alloc"] < 0).mean())
    out["book_gain_cc_bars_bps"] = float(1e4 * (hold["alloc"] * hold["f1"]).mean())
    return out
