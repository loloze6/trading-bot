def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    dbg = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            down = (r1 < 0).astype(float).where(r1.notna())
            ds20 = down.rolling(20, min_periods=20).mean()
            ret20 = c / c.shift(20) - 1
            ret10 = c / c.shift(10) - 1
            vol20 = r1.rolling(20, min_periods=20).std()
            vol90 = r1.rolling(90, min_periods=60).std()
            ma200 = c.rolling(200, min_periods=150).mean()
            f10 = c.shift(-10) / c - 1
            lh = "debug_info.components.down_share.last_history_value"
            pp = "debug_info.components.down_share.post_pipeline_value"
            sub = b[b["regime_trend"] == "falling"]
            dbg.append({"coin": coin, "win": w, "falling_bars": len(sub),
                        "lh_nonnull": sub[lh].notna().sum() if lh in b else -1,
                        "lh_mean": pd.to_numeric(sub[lh], errors="coerce").mean() if lh in b else np.nan,
                        "pp_nonnull": sub[pp].notna().sum() if pp in b else -1,
                        "pp_min": pd.to_numeric(sub[pp], errors="coerce").min() if pp in b else np.nan})
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "ds20": ds20, "ret20": ret20, "ret10": ret10,
                               "vr": vol20 / vol90, "dma200": c / ma200 - 1,
                               "f10": f10,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values,
                               "year": pd.to_datetime(b["timestamp"]).dt.year.values})
            rows.append(df)
    dbg = pd.DataFrame(dbg)
    out["debug_falling"] = dbg[["falling_bars", "lh_nonnull", "pp_nonnull"]].sum()
    out["debug_lh_mean"] = float(dbg["lh_mean"].mean())
    out["debug_pp_min"] = float(dbg["pp_min"].min())
    d = pd.concat(rows, ignore_index=True)
    g = d[(d["pos"] % 10 == 0) & d["f10"].notna()]
    drift = g.groupby("coin")["f10"].mean(); usual = g.groupby("coin")["f10"].std()
    g = g.assign(ex=g["f10"] - g["coin"].map(drift), st=(g["f10"] - g["coin"].map(drift)) / g["coin"].map(usual))
    def tday(sub):
        x = sub[["ex", "day"]].dropna(); m = x["ex"].mean()
        dev = (x["ex"] - m).groupby(x["day"]).sum(); se = np.sqrt((dev ** 2).sum()) / len(x)
        return pd.Series({"mean_ex10": m, "t": m / se if se > 0 else np.nan, "n": len(x), "days": x["day"].nunique(), "mean_st": sub["st"].mean()})
    def slope_t(sub, xcol):
        x = sub[[xcol, "ex", "day"]].dropna()
        X = x[xcol] - x[xcol].mean(); y = x["ex"] - x["ex"].mean()
        b = (X * y).sum() / (X ** 2).sum(); e = y - b * X
        sc = (X * e).groupby(x["day"]).sum(); se = np.sqrt((sc ** 2).sum()) / (X ** 2).sum()
        return pd.Series({"slope": b, "t": b / se, "n": len(x), "days": x["day"].nunique()})
    fc = g[(g["trend"] == "falling") & (g["agit"] == "calm")]
    fa = g[(g["trend"] == "falling") & (g["agit"] == "agitated")]
    out["falling_calm_by_window"] = pd.DataFrame({w: tday(s) for w, s in fc.groupby("win")}).T
    out["falling_calm_by_year"] = pd.DataFrame({y: tday(s) for y, s in fc.groupby("year")}).T
    out["falling_calm_by_coin"] = pd.DataFrame({k: tday(s) for k, s in fc.groupby("coin")}).T
    sl = {}
    for nm, s in [("falling_calm", fc), ("falling_agitated", fa), ("falling_all", g[g["trend"] == "falling"]),
                  ("rising_all", g[g["trend"] == "rising"]), ("choppy_all", g[g["trend"] == "choppy"])]:
        for xc in ["ds20", "ret20", "ret10", "dma200", "vr"]:
            sl[(nm, xc)] = slope_t(s, xc)
    out["slopes"] = pd.DataFrame(sl).T
    fa2 = fa.dropna(subset=["dma200"]).copy()
    fa2["q"] = pd.qcut(fa2["dma200"], 3, labels=False)
    out["falling_agitated_dma200_tercile"] = pd.DataFrame({k: tday(s) for k, s in fa2.groupby("q")}).T
    fc2 = fc.dropna(subset=["dma200"]).copy()
    fc2["q"] = pd.qcut(fc2["dma200"], 3, labels=False)
    out["falling_calm_dma200_tercile"] = pd.DataFrame({k: tday(s) for k, s in fc2.groupby("q")}).T
    out["falling_agitated_by_window"] = pd.DataFrame({w: tday(s) for w, s in fa.groupby("win")}).T
    return out
