def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "fwd10": c.shift(-10) / c - 1,
                "fwd5": c.shift(-5) / c - 1,
                "ret5": c / c.shift(5) - 1,
                "ret10": c / c.shift(10) - 1,
                "ret20": c / c.shift(20) - 1,
                "ret30": c / c.shift(30) - 1,
                "vol20": r1.rolling(20).std(),
                "vr30": v.rolling(30).mean() / v.shift(30).rolling(30).mean() - 1,
                "vr5": v.rolling(5).mean() / v.shift(5).rolling(25).mean() - 1,
                "pos20": (c - l.rolling(20).min()) / (h.rolling(20).max() - l.rolling(20).min()),
                "dist50": c / c.rolling(50).mean() - 1,
                "r1": r1,
                "rng1": (h - l) / c,
                "clpos": (c - l) / (h - l),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
            })
            f["grid"] = (np.arange(len(f)) % 10 == 0)
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    # coin mean 10d return over all windows (grid)
    g = d[d.grid].dropna(subset=["fwd10"])
    drift = g.groupby("coin")["fwd10"].mean()
    d["ex10"] = d["fwd10"] - d["coin"].map(drift)
    ra = d[d.ra & d.grid].dropna(subset=["ex10"])
    out = {}
    out["n_ra_grid"] = len(ra)
    out["ra_ex10_mean_t"] = pd.Series({"mean": ra.ex10.mean(), "t": stats.ttest_1samp(ra.ex10, 0).statistic, "n": len(ra)})
    res = {}
    for col in ["ret5","ret10","ret20","ret30","vol20","vr30","vr5","pos20","dist50","r1","rng1","clpos"]:
        s = ra.dropna(subset=[col])
        if len(s) < 30: continue
        q = pd.qcut(s[col].rank(method="first"), 3, labels=["lo","mid","hi"])
        m = s.groupby(q)["ex10"].mean()
        rho, p = stats.spearmanr(s[col], s.ex10)
        res[col] = {"lo": m["lo"], "mid": m["mid"], "hi": m["hi"],
                    "t_hi_lo": stats.ttest_ind(s.ex10[q=="hi"], s.ex10[q=="lo"], equal_var=False).statistic,
                    "rho": rho, "p": p, "n": len(s)}
    out["ra_terciles_ex10"] = pd.DataFrame(res).T
    out["ra_by_coin"] = ra.groupby("coin")["ex10"].agg(["mean","count"])
    out["ra_by_win"] = ra.groupby("win")["ex10"].agg(["mean","count"])
    # all-regime comparison for ret20 and dist50
    allg = d[d.grid].dropna(subset=["ex10"])
    res2 = {}
    for reg, s0 in [("ra", ra), ("rising_calm", allg[(d.loc[allg.index,"ra"]==False)])]:
        pass
    # daily book by weekday in regime
    dd = d[d.ra].dropna(subset=["r1"])
    d["nx1"] = d.groupby(["coin","win"])["r1"].shift(-1)
    dr = d[d.ra].dropna(subset=["nx1"])
    out["ra_next1_by_wd"] = dr.groupby("wd")["nx1"].agg(["mean","count", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    # book pnl by position sign
    dr = dr.assign(pnl=dr.pos * dr.nx1)
    out["book_by_side"] = dr.groupby(np.sign(dr.pos))["pnl"].agg(["mean","count","sum"])
    return out
