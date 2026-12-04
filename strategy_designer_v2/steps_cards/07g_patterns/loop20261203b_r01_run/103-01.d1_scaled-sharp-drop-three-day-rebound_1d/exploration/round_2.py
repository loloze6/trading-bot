def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            mad = r1.abs().rolling(20, min_periods=15).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "r1": r1, "sc": r1 / mad,
                "cl": (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "rng": (b["high"] - b["low"]) / c / mad,
                "f1": c.shift(-1) / c - 1,
                "d2": c.shift(-2) / c.shift(-1) - 1,
                "d3": c.shift(-3) / c.shift(-2) - 1,
                "f2": c.shift(-2) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "alloc": b["postRebalance_current_allocation"],
                "bv": b["postRebalance_total_value"].astype(float),
            })
            df["bret"] = df["bv"].shift(-1) / df["bv"] - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    m1 = d.groupby("coin")["f1"].mean()
    d["xf1"] = d["f1"] - d["coin"].map(m1)
    d["xd2"] = d["d2"] - d["coin"].map(m1)
    d["xd3"] = d["d3"] - d["coin"].map(m1)
    ca = d[(d.trend == "choppy") & (d.agit == "agitated")].copy()
    out = {}
    dn = ca[ca.sc < 0].dropna(subset=["xf1"]).copy()
    dn["bin"] = pd.qcut(dn["sc"], 5, labels=False)
    def ag(g, col):
        s = g[col].dropna()
        return pd.Series({"n": len(s), "mean": s.mean(), "t": s.mean() / s.std() * np.sqrt(len(s))})
    out["CA down days sc quint: day1"] = dn.groupby("bin").apply(lambda g: pd.concat([g["sc"].agg(["min","max"]), ag(g,"xf1")])).round(4)
    out["CA down days sc quint: day2"] = dn.groupby("bin").apply(lambda g: ag(g,"xd2")).round(4)
    out["CA down days sc quint: day3"] = dn.groupby("bin").apply(lambda g: ag(g,"xd3")).round(4)
    # graded regression among down days, day 1, with cl
    g = dn.dropna(subset=["cl"])
    X = np.column_stack([np.ones(len(g)), -g["sc"].values, (1 - g["cl"]).values])
    y = g["xf1"].values
    beta, res, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ beta
    s2 = e @ e / (len(y) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["down days OLS xf1 on -sc and 1-cl: beta"] = pd.Series(beta, index=["c","-sc","1-cl"]).round(5)
    out["down days OLS: t"] = pd.Series(beta / se, index=["c","-sc","1-cl"]).round(3)
    # all CA days: regress xf1 on -sc and (1-cl)
    a = ca.dropna(subset=["xf1","cl","sc"])
    X = np.column_stack([np.ones(len(a)), -a["sc"].clip(upper=0).values, (0.5 - a["cl"]).values])
    y = a["xf1"].values
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ beta; s2 = e @ e / (len(y) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["all CA OLS xf1 on fall depth and low-close: t"] = pd.Series(beta / se, index=["c","fall","lowclose"]).round(3)
    # deep falls by window: sc<-0.88 day1
    deep = ca[ca.sc < -0.88].dropna(subset=["xf1"])
    out["deep falls by window xf1"] = deep.groupby("win")["xf1"].agg(["size","mean"]).round(4)
    out["deep falls share windows positive"] = float((deep.groupby("win")["xf1"].mean() > 0).mean())
    # by coin
    out["deep falls by coin xf1"] = deep.groupby("coin")["xf1"].agg(["size","mean"]).round(4)
    # same in other regimes for contrast
    for nm, sub in [("choppy calm", d[(d.trend=="choppy")&(d.agit=="calm")]),
                    ("rising agitated", d[(d.trend=="rising")&(d.agit=="agitated")]),
                    ("falling agitated", d[(d.trend=="falling")&(d.agit=="agitated")])]:
        s = sub[sub.sc < -0.88]["xf1"].dropna()
        out["deep fall day1 in " + nm] = "n=%d mean=%.4f t=%.2f" % (len(s), s.mean(), s.mean()/s.std()*np.sqrt(len(s)))
    # Tuesday by window
    tu = ca[ca.wd == 1].dropna(subset=["xf1"])
    out["CA Monday-close->Tue by window share pos"] = float((tu.groupby("win")["xf1"].mean() > 0).mean())
    # wide-range day after high close etc: rng top quint split by sign
    wr = ca[ca.rng > ca.rng.quantile(0.8)].dropna(subset=["xf1"])
    out["CA wide days by sign of r1"] = wr.groupby(wr.r1 < 0)["xf1"].agg(["size","mean","std"]).round(4)
    return out
