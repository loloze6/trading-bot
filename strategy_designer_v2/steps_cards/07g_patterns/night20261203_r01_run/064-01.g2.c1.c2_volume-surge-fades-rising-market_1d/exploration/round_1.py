def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = 5
    rows = []
    allret = {}
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            fwd = c.shift(-H) / c - 1
            g = b.iloc[::H].copy()
            g["fwd"] = fwd.iloc[::H]
            rs.append(g["fwd"].dropna())
            b["fwd"] = fwd
            b["r1"] = c.pct_change()
            b["r5"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            b["r60"] = c / c.shift(60) - 1
            vol20 = b["r1"].rolling(20).std()
            b["vol20"] = vol20
            b["z1"] = b["r1"] / vol20
            b["z5"] = b["r5"] / (vol20 * np.sqrt(5))
            b["z20"] = b["r20"] / (vol20 * np.sqrt(20))
            b["hi20"] = c / c.rolling(20).max() - 1
            b["hi60"] = c / c.rolling(60).max() - 1
            b["clpos"] = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["range"] = (b["high"] - b["low"]) / c / vol20
            b["volratio"] = np.log(b["volume"].rolling(5).mean() / b["volume"].rolling(30).mean())
            b["volchg30"] = np.log(b["volume"].rolling(30).mean() / b["volume"].shift(30).rolling(30).mean())
            b["vr_ratio"] = vol20 / b["r1"].rolling(90).std()
            b["upstreak"] = b["r1"].gt(0).groupby((~b["r1"].gt(0)).cumsum()).cumsum()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["dayid"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["coin"] = coin; b["win"] = w
            b["ongrid"] = (np.arange(len(b)) % H) == 0
            rows.append(b)
        allret[coin] = pd.concat(rs).mean()
    df = pd.concat(rows, ignore_index=True)
    df["drift"] = df["coin"].map(allret)
    df["ex"] = df["fwd"] - df["drift"]
    ra = df[(df.regime_trend == "rising") & (df.regime_agitation == "agitated") & df.ongrid & df.fwd.notna()].copy()
    out["n_ra_grid"] = len(ra)
    out["n_ra_days"] = ra.dayid.nunique()
    out["ra_mean_ex"] = ra.ex.mean()
    out["ra_by_coin"] = ra.groupby("coin").ex.agg(["count", "mean"])
    feats = ["r1","z1","r5","z5","r20","z20","r60","hi20","hi60","clpos","range","volratio","volchg30","vr_ratio","vol20","upstreak"]
    res = []
    for f in feats:
        s = ra[[f, "ex", "dayid"]].dropna()
        if len(s) < 50: continue
        s["q"] = pd.qcut(s[f].rank(method="first"), 5, labels=False)
        m = s.groupby("q").ex.mean()
        # day-clustered slope t on rank-standardised feature
        x = (s[f] - s[f].mean()) / s[f].std()
        X = np.column_stack([np.ones(len(s)), x.values]); y = s.ex.values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2,2))
        for _, idx in s.groupby("dayid").indices.items():
            u = X[idx].T @ e[idx]; meat += np.outer(u, u)
        V = XtXi @ meat @ XtXi
        res.append({"f": f, "n": len(s), "q1": m.iloc[0], "q2": m.iloc[1], "q3": m.iloc[2], "q4": m.iloc[3], "q5": m.iloc[4], "slope": beta[1], "t": beta[1]/np.sqrt(V[1,1])})
    out["ra_quintiles"] = pd.DataFrame(res).set_index("f").round(4)
    out["ra_weekday"] = ra.groupby("wd").ex.agg(["count","mean"]).round(4)
    out["ra_window"] = ra.groupby("win").ex.agg(["count","mean"]).round(4)
    # compare rising calm
    rc = df[(df.regime_trend == "rising") & (df.regime_agitation == "calm") & df.ongrid & df.fwd.notna()]
    out["rc_mean_ex"] = rc.ex.mean(); out["n_rc"] = len(rc)
    # book on RA days
    d = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            bb = data["bars"][coin][w]
            dd = dd.copy(); dd["coin"]=coin
            dd["trend"] = bb["regime_trend"].values[:len(dd)] if len(bb)==len(dd) else np.nan
            dd["agit"] = bb["regime_agitation"].values[:len(dd)] if len(bb)==len(dd) else np.nan
            dd["alloc"] = bb["postRebalance_current_allocation"].values[:len(dd)] if len(bb)==len(dd) else np.nan
            dd["nxt"] = dd["coin_return"].shift(-1)
            d.append(dd)
    D = pd.concat(d)
    Dra = D[(D.trend=="rising")&(D.agit=="agitated")]
    out["ra_days_alloc_sign"] = pd.Series({"long": (Dra.alloc>0).mean(), "short": (Dra.alloc<0).mean()})
    out["ra_pos_gain_long_vs_short"] = Dra.assign(g=Dra.alloc*Dra.nxt).groupby(np.sign(Dra.alloc)).g.agg(["count","mean"])
    return out
