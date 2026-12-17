def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(20, min_periods=20).std()
            z1 = r / vol
            df = pd.DataFrame({
                "coin": coin, "win": w, "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "pos": np.arange(len(b)), "z_lag2": z1.shift(2), "z0": z1,
                "slide": (c / c.shift(2) - 1) / vol,
                "ret10": (c / c.shift(10) - 1) / (vol * np.sqrt(10)),
                "ret20": (c / c.shift(20) - 1) / (vol * np.sqrt(20)),
                "fwd10": c.shift(-10) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "gain": b["postRebalance_current_allocation"].astype(float) * (c.shift(-1) / c - 1),
            })
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    grid = A[A["pos"] % 10 == 0]
    drift = grid.groupby("coin")["fwd10"].mean()
    A["ex10"] = A["fwd10"] - A["coin"].map(drift)
    A["wd"] = A["day"].dt.weekday

    def summ(d, col="ex10"):
        d = d.dropna(subset=[col])
        if len(d) < 3:
            return pd.Series({"n": len(d)})
        dd = d.groupby("day")[col].sum()
        nd = len(dd)
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(nd)) if nd > 1 else np.nan
        return pd.Series({"n": len(d), "days": nd, "mean": d[col].mean(), "t_day": t, "hit_neg": (d[col] < 0).mean()})

    out = {}
    calm = A[A["agit"] == "calm"]
    # baseline calm by trend, all bars and grid
    out["calm_grid_by_trend"] = calm[calm["pos"] % 10 == 0].groupby("trend").apply(summ)
    sharp = calm[calm["z_lag2"] <= -2].copy()
    # slid vs rebound by trend, grid-free but one per event
    sharp["slid"] = np.where(sharp["slide"] < 0, "slid", "rebound")
    out["calm_sharp_trend_slid"] = sharp.groupby(["trend", "slid"]).apply(summ)
    # grading inside falling calm sharp: slide terciles
    fc_ = sharp[sharp["trend"] == "falling"].copy()
    fc_["t3"] = pd.qcut(fc_["slide"], 3, labels=False, duplicates="drop")
    out["falling_calm_sharp_slide_terciles"] = fc_.groupby("t3").apply(lambda d: pd.concat([summ(d), pd.Series({"slide_mean": d["slide"].mean()})]))
    out["falling_calm_sharp_spearman_slide_ex10"] = float(fc_[["slide", "ex10"]].dropna().corr(method="spearman").iloc[0, 1])
    # calm slide no sharp, by trend, grid only
    ns = calm[(calm["z_lag2"] > -1) & (calm["pos"] % 10 == 0)].copy()
    ns["sq"] = pd.qcut(ns["slide"], 4, labels=False, duplicates="drop")
    out["calm_grid_no_sharp_slide_quartile"] = ns.groupby("sq").apply(summ)
    # calm grid: graded 20-day scaled return quintiles, falling calm only
    g = calm[(calm["pos"] % 10 == 0)].dropna(subset=["ret20", "ex10"]).copy()
    g["q"] = pd.qcut(g["ret20"], 5, labels=False)
    out["calm_grid_ret20_quintile"] = g.groupby("q").apply(lambda d: pd.concat([summ(d), pd.Series({"r20": d["ret20"].mean()})]))
    out["calm_grid_spearman_ret20_ex10"] = float(g[["ret20", "ex10"]].corr(method="spearman").iloc[0, 1])
    ag = A[(A["agit"] == "agitated") & (A["pos"] % 10 == 0)].dropna(subset=["ret20", "ex10"]).copy()
    ag["q"] = pd.qcut(ag["ret20"], 5, labels=False)
    out["agit_grid_ret20_quintile"] = ag.groupby("q").apply(lambda d: pd.concat([summ(d), pd.Series({"r20": d["ret20"].mean()})]))
    # book: gain on position bars by trend
    held = A[A["alloc"].abs() > 1e-9]
    out["book_gain_by_trend"] = held.groupby("trend")["gain"].agg(["count", "mean", "sum"])
    out["book_gain_by_coin"] = held.groupby("coin")["gain"].agg(["count", "mean", "sum"])
    out["book_gain_by_weekday"] = held.groupby("wd")["gain"].agg(["count", "mean"])
    # sharp-fall events in calm, z_lag2 depth grading among slid
    sl = sharp[sharp["slide"] < 0].copy()
    sl["zq"] = pd.qcut(sl["z_lag2"], 3, labels=False, duplicates="drop")
    out["calm_slid_by_fall_depth"] = sl.groupby("zq").apply(lambda d: pd.concat([summ(d), pd.Series({"z": d["z_lag2"].mean()})]))
    return out
