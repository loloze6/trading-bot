def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l)
            hh = h.rolling(3).max(); ll = l.rolling(3).min()
            mult = (hh - ll) / rng.rolling(20).mean()
            ret3 = c / c.shift(3) - 1
            pos3 = (c - ll) / (hh - ll)
            r1d = rng / rng.rolling(20).mean()
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            d = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(len(b)), "mult": mult, "ret3": ret3,
                              "pos3": pos3, "r1d": r1d, "ra": ra, "year": pd.to_datetime(b["timestamp"]).dt.year})
            for H in (1, 3, 5, 10):
                d[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    # coin drift per horizon on grid over all windows
    for H in (1, 3, 5, 10):
        g = D[D["i"] % H == 0]
        drift = g.groupby("coin")[f"f{H}"].mean()
        D[f"x{H}"] = D[f"f{H}"] - D["coin"].map(drift)
    R = D[D["ra"]].dropna(subset=["mult", "ret3"])
    def summ(sub, H):
        s = sub[sub["i"] % H == 0].dropna(subset=[f"x{H}"])
        if len(s) < 10: return (len(s), np.nan, np.nan, np.nan)
        q = s["mult"].rank(pct=True)
        top = s[q > 0.5][f"x{H}"]; bot = s[q <= 0.5][f"x{H}"]
        t = stats.ttest_ind(top, bot, equal_var=False).statistic
        rho = stats.spearmanr(s["mult"], s[f"x{H}"]).correlation
        return (len(s), s[f"x{H}"].mean(), t, rho)
    tab = []
    for side, sub in [("up3", R[R.ret3 > 0]), ("down3", R[R.ret3 <= 0]), ("all", R)]:
        for H in (1, 3, 5, 10):
            n, m, t, rho = summ(sub, H)
            tab.append({"side": side, "H": H, "n": n, "mean_x": m, "t_top_minus_bot": t, "spearman": rho})
    out["by side and horizon"] = pd.DataFrame(tab)
    # quintiles of mult, all RA bars, H=5
    s = R[R["i"] % 5 == 0].dropna(subset=["x5"]).copy()
    s["q"] = pd.qcut(s["mult"].rank(method="first"), 5, labels=False)
    out["quintile mult H5 all"] = s.groupby("q").agg(n=("x5", "size"), mult=("mult", "mean"), x5=("x5", "mean"), f5=("f5", "mean"), ret3=("ret3","mean"))
    s["qp"] = pd.qcut(s["pos3"].rank(method="first"), 3, labels=False)
    out["pos3 tercile x mult half H5"] = s.assign(wide=s["mult"] > s["mult"].median()).groupby(["qp", "wide"]).agg(n=("x5","size"), x5=("x5","mean"))
    # by coin and year
    out["by coin H5"] = s.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "x5": g.x5.mean(), "rho": stats.spearmanr(g.mult, g.x5).correlation}))
    out["by year H5"] = s.groupby("year").apply(lambda g: pd.Series({"n": len(g), "x5": g.x5.mean(), "rho": stats.spearmanr(g.mult, g.x5).correlation}))
    # 1-day range vs 3-day
    s10 = R[R["i"] % 10 == 0].dropna(subset=["x10"])
    out["rho r1d H5"] = stats.spearmanr(s.r1d, s.x5).correlation
    out["rho r1d H10"] = stats.spearmanr(s10.r1d, s10.x10).correlation
    out["rho ret3 H5"] = stats.spearmanr(s.ret3, s.x5).correlation
    return out
