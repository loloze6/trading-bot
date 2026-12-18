def explore(data):
    import numpy as np, pandas as pd
    H = [1, 2, 5, 10]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in range(1, 12) if f"other_close_{k}" in b.columns]
            O = pd.concat([b[f"other_close_{k}"].astype(float) for k in oc], axis=1)
            r1 = np.log(c / c.shift(1))
            om1 = np.log(O / O.shift(1)).mean(axis=1)
            r5 = np.log(c / c.shift(5))
            om5 = np.log(O / O.shift(5)).mean(axis=1)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "ts": b["timestamp"].astype(str),
                              "gap1": r1 - om1, "gap5": r5 - om5, "mkt1": om1,
                              "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1
                d[f"rel{h}"] = np.log(c.shift(-h) / c) - np.log(O.shift(-h) / O).mean(axis=1)
            # trailing z of gap1 (60, min 20) like the strategy
            m = d["gap1"].rolling(60, min_periods=20).mean(); s = d["gap1"].rolling(60, min_periods=20).std()
            d["z1"] = (d["gap1"] - m) / s
            m5 = d["gap5"].rolling(60, min_periods=20).mean(); s5 = d["gap5"].rolling(60, min_periods=20).std()
            d["z5"] = (d["gap5"] - m5) / s5
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin per h on grid
    for h in H:
        g = D[D["pos"] % h == 0]
        dr = g.groupby("coin")[f"f{h}"].mean()
        D[f"u{h}"] = D[f"f{h}"] - D["coin"].map(dr)

    def ct(x, ts):
        x = pd.Series(np.asarray(x, float)); ts = pd.Series(np.asarray(ts))
        ok = x.notna(); x = x[ok]; ts = ts[ok]
        n = len(x)
        if n < 5: return np.nan, np.nan, n
        mu = x.mean()
        ds = (x - mu).groupby(ts.values).sum()
        se = np.sqrt((ds ** 2).sum()) / n
        return mu, mu / se if se > 0 else np.nan, n

    out = {}
    def bintable(col, zc, by=None):
        res = []
        for h in H:
            g = D[(D["pos"] % h == 0) & D[zc].notna()].copy()
            g["bin"] = pd.cut(g[zc], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf],
                              labels=["<-1.5", "-1.5..-.5", "mid", ".5..1.5", ">1.5"])
            for bn, gg in g.groupby("bin", observed=True):
                mu, t, n = ct(gg[f"{col}{h}"], gg["ts"])
                res.append({"h": h, "bin": bn, "mean%": round(100 * mu, 3), "t": round(t, 2), "n": n})
        return pd.DataFrame(res)
    out["unusual by z1 bin"] = bintable("u", "z1")
    out["relative-to-others by z1 bin"] = bintable("rel", "z1")
    out["unusual by z5 bin"] = bintable("u", "z5")
    out["relative by z5 bin"] = bintable("rel", "z5")
    # by trend regime, top and bottom, h=2 and 5, unusual
    res = []
    for h in [2, 5]:
        g = D[(D["pos"] % h == 0) & D["z1"].notna()]
        for (tr, ag), gg in g.groupby(["trend", "agit"]):
            for side, sel in [("top>1", gg["z1"] > 1), ("bot<-1", gg["z1"] < -1)]:
                mu, t, n = ct(gg.loc[sel, f"u{h}"], gg.loc[sel, "ts"])
                res.append({"h": h, "regime": f"{tr} {ag}", "side": side, "mean%": round(100 * mu, 3) if mu == mu else None, "t": round(t, 2) if t == t else None, "n": n})
    out["z1 extremes by regime"] = pd.DataFrame(res)
    res = []
    g = D[(D["pos"] % 2 == 0) & D["z1"].notna()]
    for coin, gg in g.groupby("coin"):
        for side, sel in [("top>1", gg["z1"] > 1), ("bot<-1", gg["z1"] < -1)]:
            mu, t, n = ct(gg.loc[sel, "u2"], gg.loc[sel, "ts"])
            res.append({"coin": coin, "side": side, "mean%": round(100 * mu, 3), "t": round(t, 2), "n": n})
    out["z1 extremes by coin h2"] = pd.DataFrame(res)
    return out
