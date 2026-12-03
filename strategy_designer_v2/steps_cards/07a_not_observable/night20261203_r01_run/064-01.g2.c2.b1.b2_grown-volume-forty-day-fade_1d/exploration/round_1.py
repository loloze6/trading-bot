def explore(data):
    import pandas as pd, numpy as np
    H = 40
    rows = []
    cases = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            neg = b["forecast"] < 0
            grid = list(range(0, n, H))
            gv = [g for g in grid if g + H < n]
            g_ra = [g for g in gv if ra.iloc[g]]
            g_case = [g for g in gv if b["forecast"].iloc[g] < 0]
            yr = pd.to_datetime(b["timestamp"].iloc[0]).year
            rows.append({"coin": coin, "window": w, "year": yr, "bars": n,
                         "share_rising_agit": ra.mean(), "share_fc_neg": neg.mean(),
                         "share_fc_neg_in_ra": neg[ra].mean() if ra.any() else np.nan,
                         "grid_valid": len(gv), "grid_in_ra": len(g_ra), "cases": len(g_case)})
            for g in g_case:
                r = b["close"].iloc[g + H] / b["close"].iloc[g] - 1
                cases.append({"coin": coin, "window": w, "year": yr, "ret": r,
                              "absfc": -b["forecast"].iloc[g],
                              "day": pd.to_datetime(b["timestamp"].iloc[g]).normalize()})
    df = pd.DataFrame(rows)
    cs = pd.DataFrame(cases)
    by_coin = df.groupby("coin")[["bars", "grid_valid", "grid_in_ra", "cases"]].sum()
    by_coin["share_rising_agit"] = df.groupby("coin")["share_rising_agit"].mean()
    by_window = df.groupby("window")[["bars", "grid_valid", "grid_in_ra", "cases"]].sum()
    by_window["coins"] = df.groupby("window")["coin"].count()
    by_year = df.groupby("year")[["grid_valid", "grid_in_ra", "cases"]].sum()
    summary = pd.Series({
        "total_bars": df["bars"].sum(), "total_grid_valid": df["grid_valid"].sum(),
        "grid_in_ra": df["grid_in_ra"].sum(), "cases": len(cs),
        "distinct_days": cs["day"].nunique() if len(cs) else 0,
        "share_bars_ra": (df["share_rising_agit"] * df["bars"]).sum() / df["bars"].sum(),
        "share_fcneg_in_ra": np.nanmean(df["share_fc_neg_in_ra"]),
        "mean_bars_per_window": df["bars"].mean(),
        "case_ret_mean": cs["ret"].mean() if len(cs) else np.nan,
        "case_ret_std": cs["ret"].std() if len(cs) else np.nan,
        "absfc_mean": cs["absfc"].mean() if len(cs) else np.nan,
        "cases_per_day_max": cs.groupby("day").size().max() if len(cs) else 0,
    })
    # forecast spread on regime bars
    allb = pd.concat([b for wins in data["bars"].values() for b in wins.values()])
    ra_all = allb[(allb["regime_trend"] == "rising") & (allb["regime_agitation"] == "agitated")]
    fc_desc = ra_all["forecast"].describe()
    fc_desc["share_zero"] = (ra_all["forecast"] == 0).mean()
    return {"summary": summary, "by_coin": by_coin, "by_window": by_window,
            "by_year": by_year, "forecast_in_regime": fc_desc,
            "cases_by_coin": cs.groupby("coin")["ret"].agg(["count", "mean", "std"]) if len(cs) else "none"}
