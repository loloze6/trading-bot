def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=15).std()
            vol90 = r1.rolling(90, min_periods=40).std()
            comp = b["debug_info.components"] if "debug_info.components" in b else None
            pp = pd.Series(np.nan, index=b.index)
            if comp is not None:
                def g(x):
                    try:
                        if isinstance(x, str):
                            import json; x = json.loads(x)
                        return float(x["day_fall"]["post_pipeline_value"])
                    except Exception:
                        return np.nan
                pp = comp.map(g)
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r1": r1, "z30": r1 / vol30, "z90": r1 / vol90,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "fall": b["regime_trend"] == "falling",
                "agit": b["regime_agitation"] == "agitated",
                "f1": c.shift(-1) / c - 1, "d2": c.shift(-2) / c.shift(-1) - 1,
                "f2": c.shift(-2) / c - 1,
                "fcst": b["forecast"].astype(float), "pp": pp})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    mu = D.groupby("coin")["f1"].mean()
    D["x1"] = D["f1"] - D["coin"].map(mu)
    D["xd2"] = D["d2"] - D["coin"].map(mu)
    out = {}

    def clslope(sub, x, y):
        sub = sub.dropna(subset=[x, y])
        if len(sub) < 20: return (np.nan, np.nan, len(sub), sub["day"].nunique())
        X = sub[x].values; Y = sub[y].values
        Xc = np.column_stack([np.ones(len(X)), X])
        beta = np.linalg.lstsq(Xc, Y, rcond=None)[0]
        e = Y - Xc @ beta
        XtXi = np.linalg.inv(Xc.T @ Xc)
        gg = pd.DataFrame(Xc * e[:, None]).groupby(sub["day"].values).sum().values
        V = XtXi @ (gg.T @ gg) @ XtXi
        return (beta[1], beta[1] / np.sqrt(V[1, 1]), len(sub), sub["day"].nunique())

    fd = D[D.fa & (D.r1 < 0)].copy()
    fd["fall_pct"] = -fd["r1"]
    fd["fall_z30"] = -fd["z30"]
    fd["fall_z90"] = -fd["z90"]
    out["corr of forecast/pp with fall size (FA down)"] = fd[["fall_pct", "fall_z30", "fall_z90", "fcst", "pp"]].corr().loc[["fall_pct", "fall_z90"]]
    res = {}
    for x in ["fall_pct", "fall_z30", "fall_z90", "fcst", "pp"]:
        for y in ["x1", "xd2"]:
            s, t, n, nd = clslope(fd, x, y)
            res[(x, y)] = {"slope": s, "t": t, "n": n, "days": nd}
    out["FA down: slope of next-day (x1) and day-2 (xd2) excess"] = pd.DataFrame(res).T

    # fall size measured against 90d swing, groups
    f2 = fd.dropna(subset=["fall_z90", "x1"]).copy()
    f2["q"] = pd.qcut(f2["fall_z90"], 4, labels=False)
    gq = f2.groupby("q").agg(n=("x1", "size"), z90=("fall_z90", "mean"), pct=("fall_pct", "mean"),
                             next_ex=("x1", "mean"), sd=("x1", "std"), up=("f1", lambda s: (s > 0).mean()),
                             day2_ex=("xd2", "mean"))
    gq["t"] = gq.next_ex / (gq.sd / np.sqrt(gq.n))
    out["FA down quartiles of fall / 90d swing"] = gq

    # top third falls by coin and year (pct)
    f3 = fd.dropna(subset=["x1"]).copy()
    thr = f3.groupby("coin")["fall_z90"].transform(lambda s: s.rank(pct=True))
    f3["big"] = thr > 2 / 3
    bc = f3.groupby(["coin", "big"]).agg(n=("x1", "size"), next_ex=("x1", "mean")).unstack()
    out["FA down by coin, big (top third of fall/90d swing) vs rest"] = bc
    by = f3.groupby(["year", "big"]).agg(n=("x1", "size"), next_ex=("x1", "mean")).unstack()
    out["FA down by year, big vs rest"] = by

    # compare regimes: fall/90d swing slope on next-day excess, down days
    D["fall_z90"] = -D["z90"]
    cmp = {}
    for name, m in [("falling agitated", D.fa), ("falling calm", D.fall & ~D.agit & (D.regime_dummy if False else True)),
                    ("not falling, agitated", ~D.fall & D.agit), ("not falling, calm", ~D.fall & ~D.agit), ("all", True)]:
        sub = D[m & (D.r1 < 0)] if not isinstance(m, bool) else D[D.r1 < 0]
        s, t, n, nd = clslope(sub, "fall_z90", "x1")
        cmp[name] = {"slope": s, "t": t, "n": n, "days": nd, "mean_ex": sub["x1"].mean()}
    out["down days by regime: slope on fall/90d swing"] = pd.DataFrame(cmp).T
    return out
