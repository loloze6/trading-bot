def explore(data):
    import numpy as np, pandas as pd
    out = {}
    H = 5
    rows = []; allret = {}
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            fwd = c.shift(-H) / c - 1
            rs.append(fwd.iloc[::H].dropna())
            b["fwd"] = fwd
            r1 = c.pct_change(); b["r1"] = r1
            for s, l in [(10, 60), (20, 60), (10, 40), (20, 90), (5, 30)]:
                b[f"vr_{s}_{l}"] = np.log(r1.rolling(s).std() / r1.rolling(l).std())
            rng = np.log(b["high"] / b["low"])
            b["rr_10_60"] = np.log(rng.rolling(10).mean() / rng.rolling(60).mean())
            b["rr_5_30"] = np.log(rng.rolling(5).mean() / rng.rolling(30).mean())
            b["volchg20"] = np.log(b["volume"].rolling(20).mean() / b["volume"].shift(20).rolling(20).mean())
            b["volchg30"] = np.log(b["volume"].rolling(30).mean() / b["volume"].shift(30).rolling(30).mean())
            b["r20"] = c / c.shift(20) - 1
            b["dayid"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["coin"] = coin; b["win"] = w
            b["ongrid"] = (np.arange(len(b)) % H) == 0
            rows.append(b)
        allret[coin] = pd.concat(rs).mean()
    df = pd.concat(rows, ignore_index=True)
    df["ex"] = df["fwd"] - df["coin"].map(allret)
    ra = df[(df.regime_trend == "rising") & (df.regime_agitation == "agitated") & df.ongrid & df.fwd.notna()].copy()
    rc = df[(df.regime_trend == "rising") & (df.regime_agitation == "calm") & df.ongrid & df.fwd.notna()].copy()
    def clt(s, f):
        s = s[[f, "ex", "dayid", "coin", "win"]].dropna()
        x = (s[f] - s[f].mean()) / s[f].std()
        X = np.column_stack([np.ones(len(s)), x.values]); y = s.ex.values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X); meat = np.zeros((2, 2))
        for _, idx in s.groupby("dayid").indices.items():
            u = X[idx].T @ e[idx]; meat += np.outer(u, u)
        V = XtXi @ meat @ XtXi
        s["q"] = pd.qcut(s[f].rank(method="first"), 3, labels=False)
        m = s.groupby("q").ex.mean()
        return s, {"n": len(s), "days": s.dayid.nunique(), "low3": m.iloc[0], "mid3": m.iloc[1], "high3": m.iloc[2], "slope": beta[1], "t": beta[1] / np.sqrt(V[1, 1])}
    feats = ["vr_10_60", "vr_20_60", "vr_10_40", "vr_20_90", "vr_5_30", "rr_10_60", "rr_5_30", "volchg20", "volchg30"]
    res = []; rres = []
    for f in feats:
        _, r = clt(ra, f); r["f"] = f; res.append(r)
        _, r2 = clt(rc, f); r2["f"] = f; rres.append(r2)
    out["ra_feats"] = pd.DataFrame(res).set_index("f").round(4)
    out["rc_feats"] = pd.DataFrame(rres).set_index("f").round(4)
    # robustness for vr_10_60 and rr_10_60
    for f in ["vr_10_60", "rr_10_60", "volchg30"]:
        s, _ = clt(ra, f)
        s["z"] = (s[f] - s[f].mean()) / s[f].std()
        out[f"{f}_by_coin_corr"] = s.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "corr": g.z.corr(g.ex)})).round(3)
        early = s.win.isin(["w3","w4","w5","w6","w7","w8","w9","w10","w11"])
        out[f"{f}_early_late"] = pd.Series({"early_n": early.sum(), "early_corr": s[early].z.corr(s[early].ex),
                                            "late_n": (~early).sum(), "late_corr": s[~early].z.corr(s[~early].ex)}).round(3)
        # top tercile total move (short direction): -fwd
        hi = s[s.q == 2]
        out[f"{f}_top_tercile_short_total"] = pd.Series({"n": len(hi), "short_total_mean": -ra.loc[hi.index, "fwd"].mean(),
                                                        "short_unusual_mean": -hi.ex.mean()}).round(4)
    return out
