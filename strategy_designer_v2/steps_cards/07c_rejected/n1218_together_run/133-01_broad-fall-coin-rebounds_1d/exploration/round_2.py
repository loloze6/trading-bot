def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            cols = [f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in b.columns]
            O = b[cols].astype(float)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "day": pd.to_datetime(b["timestamp"]).dt.strftime("%Y%m%d"),
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values})
            for L in [1, 3, 5]:
                orL = O / O.shift(L) - 1
                n = orL.notna().sum(axis=1).replace(0, np.nan)
                df[f"r{L}"] = c / c.shift(L) - 1
                df[f"sh{L}"] = (orL < 0).sum(axis=1) / n
                df[f"om{L}"] = orL.mean(axis=1)
            for h in [3, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"of{h}"] = (O.shift(-h) / O - 1).mean(axis=1)
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)

    def tstat(x, days):
        x = np.asarray(x, float); m = x.mean(); dev = x - m
        S = pd.Series(dev).groupby(np.asarray(days)).sum(); Dn = len(S)
        if Dn < 3: return np.nan, Dn
        se = np.sqrt((S ** 2).sum() * Dn / (Dn - 1)) / len(x)
        return m / se, Dn

    def slope_t(y, x, days):
        y = np.asarray(y, float); x = np.asarray(x, float)
        xc = x - x.mean(); b = (xc * (y - y.mean())).sum() / (xc ** 2).sum()
        e = (y - y.mean()) - b * xc
        S = pd.Series(xc * e).groupby(np.asarray(days)).sum(); Dn = len(S)
        se = np.sqrt((S ** 2).sum() * Dn / (Dn - 1)) / (xc ** 2).sum()
        return b, b / se, Dn

    def prep(h, L):
        g = D[D["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["u"] = g[f"f{h}"] - g["coin"].map(drift)
        g["rel"] = g[f"f{h}"] - g[f"of{h}"]
        return g.dropna(subset=["u", f"r{L}", f"sh{L}", "rel"])

    def summ(g, keys):
        out = []
        for k, s in g.groupby(keys, observed=True):
            if len(s) < 10: continue
            tu, dn = tstat(s["u"], s["day"]); tr, _ = tstat(s["rel"], s["day"])
            out.append(dict(key=str(k), n=len(s), days=dn, mean_u=s["u"].mean(), t_u=tu, mean_rel=s["rel"].mean(), t_rel=tr))
        return pd.DataFrame(out)

    res = {}
    # grading inside falls, h5 L3
    g = prep(5, 3); f = g[g["r3"] < 0]
    sl = []
    for name, x in [("share", f["sh3"]), ("depth r3", f["r3"]), ("others mean om3", f["om3"])]:
        b, t, dn = slope_t(f["u"], x, f["day"]); sl.append(dict(x=name, slope=b, t=t, days=dn, n=len(f)))
    bf = f[f["sh3"] > 0.5]
    for name, x in [("broad: share", bf["sh3"]), ("broad: depth r3", bf["r3"]), ("broad: om3", bf["om3"])]:
        b, t, dn = slope_t(bf["u"], x, bf["day"]); sl.append(dict(x=name, slope=b, t=t, days=dn, n=len(bf)))
    res["h5 falls: slopes of unusual move"] = pd.DataFrame(sl)
    f = f.copy(); f["sb"] = pd.cut(f["sh3"], [-0.01, 0.5, 0.75, 0.9, 1.0], labels=["<=50", "50-75", "75-90", "90-100"])
    res["h5 falls by share bin"] = summ(f, ["sb"])
    res["h5 falls share bin x agit"] = summ(f, ["sb", "agit"])
    res["h5 falls share bin x trend"] = summ(f, ["sb", "trend"])
    # other lookbacks and horizons, broad falls (share>0.75)
    out = []
    for L in [1, 3, 5]:
        for h in [3, 5, 10]:
            gg = prep(h, L); s = gg[(gg[f"r{L}"] < 0) & (gg[f"sh{L}"] > 0.75)]
            tu, dn = tstat(s["u"], s["day"])
            s2 = gg[(gg[f"r{L}"] > 0) & (gg[f"sh{L}"] < 0.25)]
            tu2, dn2 = tstat(s2["u"], s2["day"])
            out.append(dict(L=L, h=h, broadfall_n=len(s), days=dn, mean_u=s["u"].mean(), t=tu,
                            broadrise_n=len(s2), days2=dn2, mean_u2=s2["u"].mean(), t2=tu2))
    res["broad fall / broad rise by lookback x horizon"] = pd.DataFrame(out)
    # broad falls calm, by year and by coin
    c5 = f[(f["sh3"] > 0.75) & (f["agit"] == "calm")]
    res["h5 broad falls calm by year"] = summ(c5, ["year"])
    res["h5 broad falls calm by coin"] = summ(c5, ["coin"])
    return res
