def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    regcount = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            down = (r1 < 0).astype(float).where(r1.notna())
            ds20 = down.rolling(20, min_periods=20).mean()
            ret20 = c / c.shift(20) - 1
            ret5 = c / c.shift(5) - 1
            vol20 = r1.rolling(20, min_periods=20).std()
            vol90 = r1.rolling(90, min_periods=60).std()
            ma50 = c.rolling(50, min_periods=50).mean()
            f10 = c.shift(-10) / c - 1
            f5 = c.shift(-5) / c - 1
            f20 = c.shift(-20) / c - 1
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "ds20": ds20, "ret20": ret20, "ret5": ret5,
                               "vol20": vol20, "vol90": vol90,
                               "distma50": c / ma50 - 1,
                               "f10": f10, "f5": f5, "f20": f20,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                               "slot": b["regime"].values, "fc": b["forecast"].values,
                               "alloc": b["postRebalance_current_allocation"].values,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out["slot_by_trend"] = pd.crosstab(d["trend"], d["slot"])
    out["forecast_nonzero_share"] = float((d["fc"].fillna(0) != 0).mean())
    out["alloc_nonzero_share"] = float((d["alloc"].fillna(0) != 0).mean())
    # coin drift
    g = d[(d["pos"] % 10 == 0) & d["f10"].notna()]
    drift = g.groupby("coin")["f10"].mean()
    usual = g.groupby("coin")["f10"].std()
    g = g.assign(ex=g["f10"] - g["coin"].map(drift), st=(g["f10"] - g["coin"].map(drift)) / g["coin"].map(usual))
    def tday(s, day):
        x = pd.DataFrame({"s": s.values, "day": day.values}).dropna()
        m = x["s"].mean()
        dev = (x["s"] - m).groupby(x["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(x)
        return m, m / se if se > 0 else np.nan, len(x), x["day"].nunique()
    def summ(sub, col="ex"):
        m, t, n, nd = tday(sub[col], sub["day"])
        return pd.Series({"mean_ex10": m, "t": t, "n": n, "days": nd, "mean_st": sub["st"].mean()})
    gg = g.dropna(subset=["ds20"]).copy()
    gg["dsbin"] = pd.cut(gg["ds20"], [0, 0.4, 0.5, 0.55, 0.6, 0.7, 1.0], include_lowest=True)
    res = {}
    for tr in ["falling", "rising", "choppy"]:
        for k, s in gg[gg["trend"] == tr].groupby("dsbin", observed=True):
            res[(tr, str(k))] = summ(s)
    out["ex10_by_trend_downshare"] = pd.DataFrame(res).T
    # correlation of ds20 with ex by trend
    cr = {}
    for (tr, ag), s in gg.groupby(["trend", "agit"]):
        if len(s) > 30:
            rr, p = stats.spearmanr(s["ds20"], s["ex"])
            r2, p2 = stats.spearmanr(s["ret20"], s["ex"], nan_policy="omit")
            r3, p3 = stats.spearmanr(s["distma50"], s["ex"], nan_policy="omit")
            cr[(tr, ag)] = {"n": len(s), "rho_ds20": rr, "p_ds20": p, "rho_ret20": r2, "p_ret20": p2,
                            "rho_dma50": r3, "p_dma50": p3, "mean_ex": s["ex"].mean()}
    out["rank_corr_by_regime"] = pd.DataFrame(cr).T
    # ret20 quintiles in falling
    gf = gg[gg["trend"] == "falling"].dropna(subset=["ret20"]).copy()
    gf["q"] = pd.qcut(gf["ret20"], 5, labels=False)
    out["falling_ret20_quintile"] = pd.DataFrame({k: summ(s) for k, s in gf.groupby("q")}).T
    # vol level overall
    gv = gg.dropna(subset=["vol20", "vol90"]).copy()
    gv["vr"] = gv["vol20"] / gv["vol90"]
    gv["q"] = pd.qcut(gv["vr"], 5, labels=False)
    out["volratio_quintile_all"] = pd.DataFrame({k: summ(s) for k, s in gv.groupby("q")}).T
    # regime overall
    out["ex10_by_regime"] = pd.DataFrame({f"{a}_{b}": summ(s) for (a, b), s in gg.groupby(["trend", "agit"])}).T
    # weekday on daily returns
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(pd.DataFrame({"wd": pd.to_datetime(x["day"]).dt.weekday, "r": x["coin_return"]}))
    dd = pd.concat(dd).dropna()
    out["weekday"] = dd.groupby("wd")["r"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    return out
