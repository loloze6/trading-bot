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
            loc = (c - l) / rng
            upsh = (h - np.maximum(o, c)) / rng
            r1 = c.pct_change()
            vol = r1.rolling(30, min_periods=10).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "loc": loc, "upsh": upsh, "r1": r1, "z": r1 / vol,
                "cc": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm"),
                "fc": b["forecast"].astype(float),
            })
            for H in (1, 2, 3, 5, 10):
                df[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    # normal drift per coin, per horizon, on grid of all windows
    out = {}
    for H in (1, 2, 3, 5, 10):
        g = A[A["pos"] % H == 0]
        A[f"d{H}"] = A["coin"].map(g.groupby("coin")[f"f{H}"].mean())
        A[f"x{H}"] = A[f"f{H}"] - A[f"d{H}"]
    up = A[(A["r1"] > 0) & A["cc"]]
    def tstat(s):
        s = s.dropna()
        return pd.Series({"n": len(s), "mean%": 100 * s.mean(), "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    # 1 horizons, up days in cc, grid; short-direction excess = -x
    res = {}
    for H in (1, 2, 3, 5, 10):
        g = up[up["pos"] % H == 0]
        res[f"H{H}_all"] = tstat(-g[f"x{H}"])
        res[f"H{H}_loc_top3rd"] = tstat(-g[g["loc"] > 2/3][f"x{H}"])
        res[f"H{H}_loc_bot3rd"] = tstat(-g[g["loc"] < 1/3][f"x{H}"])
        res[f"H{H}_bigz_toploc"] = tstat(-g[(g["loc"] > 2/3) & (g["z"] > g["z"].median())][f"x{H}"])
    out["up_cc_short_excess_by_H"] = pd.DataFrame(res).T
    # 2: regression of 2-day excess on loc, z, product, all cc up days, grid 2
    g = up[up["pos"] % 2 == 0].dropna(subset=["x2", "loc", "z"])
    tab = {}
    for v in ["loc", "z", "upsh"]:
        r = stats.pearsonr(g[v], g["x2"]); tab[v] = {"corr_with_fwd2": r[0], "p": r[1], "n": len(g)}
    gg = g.assign(lz=g["loc"] * g["z"])
    r = stats.pearsonr(gg["lz"], gg["x2"]); tab["loc*z"] = {"corr_with_fwd2": r[0], "p": r[1], "n": len(g)}
    out["corr_fwd2_excess_cc_up"] = pd.DataFrame(tab).T
    # 3: quintiles of loc and z (fwd excess, raw sign)
    g = g.copy()
    g["locq"] = pd.qcut(g["loc"], 4, labels=False, duplicates="drop")
    g["zq"] = pd.qcut(g["z"], 4, labels=False, duplicates="drop")
    out["fwd2_excess_by_loc_quartile"] = g.groupby("locq")["x2"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100)
    out["fwd2_excess_by_z_quartile"] = g.groupby("zq")["x2"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100)
    # 4: per coin, per year
    out["fwd2_excess_by_coin"] = g.groupby("coin")["x2"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100)
    out["fwd2_excess_by_year"] = g.groupby("year")["x2"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100)
    # 5: all cc days by day return quartile (down days included), fwd 2 & 5
    a = A[A["cc"] & (A["pos"] % 2 == 0)].dropna(subset=["z", "x2"]).copy()
    a["zq"] = pd.qcut(a["z"], 5, labels=False)
    out["cc_all_days_fwd2_by_dayz_quint"] = a.groupby("zq").agg(n=("x2", "count"), zmean=("z", "mean"), fwd2=("x2", lambda s: 100 * s.mean()), fwd2_t=("x2", lambda s: s.mean() / s.std() * np.sqrt(len(s))))
    a5 = A[A["cc"] & (A["pos"] % 5 == 0)].dropna(subset=["z", "x5"]).copy()
    a5["zq"] = pd.qcut(a5["z"], 5, labels=False)
    out["cc_all_days_fwd5_by_dayz_quint"] = a5.groupby("zq").agg(n=("x5", "count"), fwd5=("x5", lambda s: 100 * s.mean()), t=("x5", lambda s: s.mean() / s.std() * np.sqrt(len(s))))
    # 6: same pattern outside cc for comparison
    o2 = A[(~A["cc"]) & (A["r1"] > 0) & (A["pos"] % 2 == 0)].dropna(subset=["loc", "x2"]).copy()
    o2["locq"] = pd.qcut(o2["loc"], 4, labels=False)
    out["outside_cc_up_fwd2_by_loc_q"] = o2.groupby("locq")["x2"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100)
    out["cc_share_days"] = float(A["cc"].mean())
    return out
