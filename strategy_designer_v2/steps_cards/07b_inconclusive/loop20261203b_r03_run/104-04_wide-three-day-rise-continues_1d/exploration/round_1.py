def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    hs = [2, 3, 5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            r3 = hi.rolling(3).max() - lo.rolling(3).min()
            mr = (hi - lo).rolling(20).mean()
            mult = r3 / mr
            up3 = c > c.shift(3)
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "mult": mult, "up3": up3, "ra": ra, "fc": b["forecast"].astype(float),
                              "ret3": c / c.shift(3) - 1})
            for h in hs:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin per h on grid
    for h in hs:
        g = D[D["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(drift)
    g5 = D[(D["pos"] % 5 == 0) & D["ra"]].dropna(subset=["x5", "mult"])
    # quintiles of mult among up3 vs down3
    res = []
    for up, gg in g5.groupby("up3"):
        q = pd.qcut(gg["mult"], 4, labels=False, duplicates="drop")
        for k, s in gg.groupby(q)["x5"]:
            res.append({"up3": up, "quart": k, "n": len(s), "mean_x5": s.mean(), "t": s.mean() / (s.std() / np.sqrt(len(s)))})
    out["x5 by up3 and mult quartile (ra grid)"] = pd.DataFrame(res)
    # slope with all ra cases, and up3 only, on several horizons
    res = []
    for h in hs:
        gh = D[(D["pos"] % h == 0) & D["ra"]].dropna(subset=[f"x{h}", "mult"])
        for lab, sub in [("all", gh), ("up3", gh[gh["up3"]]), ("down3", gh[~gh["up3"]])]:
            if len(sub) > 10:
                sl = stats.linregress(sub["mult"], sub[f"x{h}"])
                res.append({"h": h, "set": lab, "n": len(sub), "slope": sl.slope, "t": sl.slope / sl.stderr,
                            "mean_x": sub[f"x{h}"].mean(), "t_mean": sub[f"x{h}"].mean() / (sub[f"x{h}"].std() / np.sqrt(len(sub)))})
    out["slope by horizon and set"] = pd.DataFrame(res)
    # by coin and by year for up3 grid h5
    u = g5[g5["up3"]].copy()
    res = []
    for coin, s in u.groupby("coin"):
        if len(s) > 5:
            sl = stats.linregress(s["mult"], s["x5"])
            res.append({"coin": coin, "n": len(s), "slope": sl.slope, "t": sl.slope / sl.stderr, "mean_x": s["x5"].mean()})
    out["by coin up3 h5"] = pd.DataFrame(res)
    res = []
    for w, s in u.groupby("win"):
        res.append({"win": w, "n": len(s), "mean_x": s["x5"].mean(), "corr": s[["mult", "x5"]].corr().iloc[0, 1] if len(s) > 3 else np.nan})
    out["by window up3 h5"] = pd.DataFrame(res)
    # does 3d return matter: interaction mult vs ret3
    res = []
    q = pd.qcut(u["ret3"], 3, labels=False)
    for k, s in u.groupby(q):
        sl = stats.linregress(s["mult"], s["x5"])
        res.append({"ret3_tercile": k, "n": len(s), "mean_ret3": s["ret3"].mean(), "mean_x5": s["x5"].mean(), "slope_t": sl.slope / sl.stderr})
    out["by ret3 tercile"] = pd.DataFrame(res)
    return out
