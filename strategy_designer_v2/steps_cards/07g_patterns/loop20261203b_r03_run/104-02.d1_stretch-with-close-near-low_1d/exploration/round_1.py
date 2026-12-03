def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            fwd = pd.Series(c).shift(-H) / pd.Series(c) - 1
            g = fwd.iloc[::H].dropna()
            allr.extend(g.tolist())
        drift[coin] = np.mean(allr) if allr else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            cl, hi, lo = b["close"], b["high"], b["low"]
            r1 = cl.pct_change()
            sd20 = r1.rolling(20).std()
            hh3 = hi.rolling(3).max(); ll3 = lo.rolling(3).min()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "rng3": (hh3 - ll3) / cl / sd20,
                "rng1": (hi - lo) / cl / sd20,
                "loc3": (cl - (hh3 + ll3) / 2) / ((hh3 - ll3) / 2),
                "ret1": r1 / sd20,
                "ret3": (cl / cl.shift(3) - 1) / sd20,
                "ret10": (cl / cl.shift(10) - 1) / sd20,
                "ret20": (cl / cl.shift(20) - 1) / sd20,
                "dist20h": (cl / hi.rolling(20).max() - 1) / sd20,
                "dist200": cl / cl.rolling(60).mean() - 1,
                "volr": sd20 / r1.rolling(60).std(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fwd": cl.shift(-H) / cl - 1,
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "fc": b["forecast"],
            })
            f["ex"] = f["fwd"] - drift[coin]
            f["pos"] = np.arange(len(f))
            rows.append(f)
    d = pd.concat(rows)
    d = d[(d["pos"] % H == 0) & d["fwd"].notna()]
    out = {}
    ra = d[d["ra"]]
    out["n_ra_all"] = pd.Series({"ra": len(ra), "all": len(d), "ra_mean_ex": ra["ex"].mean(),
                                  "ra_t": stats.ttest_1samp(ra["ex"], 0).statistic,
                                  "all_mean_ex": d["ex"].mean()})
    res = {}
    for col in ["rng3", "rng1", "loc3", "ret1", "ret3", "ret10", "ret20", "dist20h", "dist200", "volr"]:
        s = ra[[col, "ex"]].replace([np.inf, -np.inf], np.nan).dropna()
        if len(s) < 30: continue
        sl = stats.linregress(s[col], s["ex"])
        q = pd.qcut(s[col].rank(method="first"), 5, labels=False)
        m = s.groupby(q)["ex"].mean()
        res[col] = {"n": len(s), "slope_t": sl.slope / sl.stderr, "q1": m[0], "q2": m[1], "q3": m[2], "q4": m[3], "q5": m[4]}
    out["ra_feature_quintiles"] = pd.DataFrame(res).T
    # rng3 split by loc3 half
    s = ra[["rng3", "loc3", "ex"]].dropna()
    for nm, sub in [("loc_low", s[s.loc3 < 0]), ("loc_high", s[s.loc3 >= 0])]:
        sl = stats.linregress(sub["rng3"], sub["ex"])
        out[f"rng3_in_{nm}"] = pd.Series({"n": len(sub), "mean_ex": sub["ex"].mean(), "slope_t": sl.slope / sl.stderr})
    out["ra_by_weekday"] = ra.groupby("wd")["ex"].agg(["count", "mean"])
    out["ra_by_coin"] = ra.groupby("coin")["ex"].agg(["count", "mean"])
    out["ra_by_win"] = ra.groupby("win")["ex"].agg(["count", "mean"])
    return out
