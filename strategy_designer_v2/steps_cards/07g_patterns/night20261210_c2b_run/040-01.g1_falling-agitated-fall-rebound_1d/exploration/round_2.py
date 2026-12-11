def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            sd60 = r1.rolling(60).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos_in_win": np.arange(len(b)),
                "z1": r1 / sd20, "r1": r1,
                "volrel": sd20 / sd60,
                "up_streak": (r1 > 0).astype(int).groupby((r1 <= 0).cumsum()).cumsum(),
                "r10": c / c.shift(10) - 1,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "n1": c.shift(-1) / c - 1, "n2": c.shift(-2) / c - 1,
                "n5": c.shift(-5) / c - 1, "n10": c.shift(-10) / c - 1,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for k in ["n1", "n2", "n5", "n10"]:
        d[k + "x"] = d[k] - d["coin"].map(d.groupby("coin")[k].mean())
    fa = d[d.fa].copy()
    out = {}
    # weekday robustness: Friday and Saturday by window and by coin
    fa["fri"] = fa.wd == 4; fa["sat"] = fa.wd == 5
    out["fri-sat by window"] = fa[fa.wd.isin([4, 5])].groupby(["win", "wd"])["n1x"].agg(["mean", "count"]).unstack()
    out["fri-sat by coin"] = fa[fa.wd.isin([4, 5])].groupby(["coin", "wd"])["n1x"].agg(["mean", "count"]).unstack()
    # all-regime weekday for contrast
    out["weekday all bars n1x"] = d.groupby("wd")["n1x"].agg(["mean", "count", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    # extreme falls: deciles of z1 (down days only)
    dn = fa[fa.z1 < 0].dropna(subset=["z1", "n1x"])
    q = pd.qcut(dn.z1.rank(method="first"), 4, labels=False)
    out["down-day z1 quartile n1x/n2x"] = dn.groupby(q)[["z1", "n1x", "n2x"]].mean().assign(n=dn.groupby(q).size())
    # up days in FA: continuation?
    up = fa[fa.z1 > 0].dropna(subset=["z1", "n1x"])
    qu = pd.qcut(up.z1.rank(method="first"), 4, labels=False)
    out["up-day z1 quartile n1x"] = up.groupby(qu)[["z1", "n1x"]].mean().assign(n=up.groupby(qu).size())
    res = []
    for f in ["volrel", "up_streak", "r10", "z1"]:
        for k, step in [("n2x", 2), ("n5x", 5), ("n10x", 10)]:
            s = fa[fa.pos_in_win % step == 0][[f, k]].dropna()
            if len(s) < 25: continue
            rho, p = stats.spearmanr(s[f], s[k])
            res.append({"feat": f, "h": k, "n": len(s), "rho": round(rho, 3), "p": round(p, 4)})
    out["more features"] = pd.DataFrame(res)
    out["fa by coin"] = fa.groupby("coin")["n1x"].agg(["mean", "count"])
    return out
