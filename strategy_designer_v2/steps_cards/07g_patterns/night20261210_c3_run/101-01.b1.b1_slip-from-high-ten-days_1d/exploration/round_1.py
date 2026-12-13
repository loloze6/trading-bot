def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["fwd3"] = c.shift(-3) / c - 1
            sd = r1.rolling(30, min_periods=20).std()
            b["sd30"] = sd
            b["ret1"] = r1 / sd
            b["ret5"] = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            b["ret20"] = (c / c.shift(20) - 1) / (sd * np.sqrt(20))
            hi = c.rolling(20, min_periods=10).max()
            b["slip"] = (c - hi) / hi / sd
            lo = c.rolling(20, min_periods=10).min()
            b["rangepos"] = (c - lo) / (hi - lo)
            b["volratio"] = r1.rolling(5).std() / sd
            vol = b["volume"].astype(float)
            b["vsurge"] = np.log(vol / vol.rolling(20, min_periods=10).mean())
            rng = (b["high"] - b["low"]).astype(float)
            b["clv"] = ((c - b["low"]) - (b["high"] - c)) / rng.replace(0, np.nan)
            b["width"] = rng / c / sd
            b["upstreak"] = r1.gt(0).astype(int).groupby(r1.le(0).cumsum()).cumsum()
            b["grid"] = (np.arange(len(b)) % H) == 0
            b["coin"] = coin; b["win"] = w
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    # demean fwd by coin pooled grid mean
    g = df[df["grid"] & df["fwd"].notna()]
    m = g.groupby("coin")["fwd"].mean()
    df["fwdx"] = df["fwd"] - df["coin"].map(m)
    rc = df[df["rc"] & df["grid"] & df["fwdx"].notna()]
    out = {"n_rc_grid": len(rc), "rc_mean_fwdx": rc["fwdx"].mean(), "rc_mean_fwd": rc["fwd"].mean(),
           "all_grid_mean_fwd": g["fwd"].mean()}
    feats = ["slip","ret1","ret5","ret20","rangepos","volratio","vsurge","clv","width","upstreak"]
    res = []
    for f in feats:
        d = rc[[f,"fwdx"]].dropna()
        if len(d) < 30: continue
        sl = stats.linregress(d[f], d["fwdx"])
        q = pd.qcut(d[f].rank(method="first"), 4, labels=False)
        qm = d.groupby(q)["fwdx"].mean()
        res.append([f, len(d), sl.rvalue, sl.rvalue*np.sqrt(len(d)-2)/np.sqrt(1-sl.rvalue**2), *qm.values])
    out["rc_feature_vs_fwd10x"] = pd.DataFrame(res, columns=["feat","n","corr","t","q1","q2","q3","q4"])
    # all-bars overlapping in rc for 1-day fwd (daily, non-overlapping by construction)
    rcd = df[df["rc"] & df["fwd1"].notna()]
    res2 = []
    for f in feats:
        d = rcd[[f,"fwd1"]].dropna()
        sl = stats.linregress(d[f], d["fwd1"])
        q = pd.qcut(d[f].rank(method="first"), 5, labels=False)
        qm = d.groupby(q)["fwd1"].mean()
        res2.append([f, len(d), sl.rvalue*np.sqrt(len(d)-2)/np.sqrt(1-sl.rvalue**2), *qm.values])
    out["rc_feature_vs_fwd1"] = pd.DataFrame(res2, columns=["feat","n","t","q1","q2","q3","q4","q5"])
    out["rc_fwd1_by_weekday"] = rcd.groupby("wd")["fwd1"].agg(["mean","count", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    out["rc_fwd10_by_year"] = rc.groupby("yr")["fwd"].agg(["mean","count"])
    out["rc_by_coin"] = rc.groupby("coin")["fwd"].agg(["mean","count"])
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"]=coin; dd.append(d)
    dd = pd.concat(dd)
    out["book_ret_stats"] = dd["book_return"].describe()
    return out
