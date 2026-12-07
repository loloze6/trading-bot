def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; r = c.pct_change()
            sd = r.rolling(20).std()
            b["width"] = (b["high"] - b["low"]) / c / sd
            b["z1"] = r / sd
            b["ret1"] = r
            b["up20"] = c / c.shift(20) - 1
            b["up20z"] = b["up20"] / (sd * np.sqrt(20))
            b["up5"] = c / c.shift(5) - 1
            b["up5z"] = b["up5"] / (sd * np.sqrt(5))
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (c - b["low"]) / rng
            b["body"] = (c - b["open"]) / rng
            for h in (3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    drift = {h: d[d["pos"] % h == 0].groupby("coin")[f"f{h}"].mean() for h in (3, 5, 10)}
    ra = d[d["ra"]].copy()
    out = {}
    def slope_cl(s, x, e):
        X = s[x].values; Y = e.values
        Xc = X - X.mean()
        b1 = (Xc * (Y - Y.mean())).sum() / (Xc ** 2).sum()
        b0 = Y.mean() - b1 * X.mean()
        res = Y - b0 - b1 * X
        sc = pd.Series(Xc * res).groupby(s["day"].values).sum()
        G = len(sc); N = len(Y)
        var = (sc ** 2).sum() / (Xc ** 2).sum() ** 2 * G / (G - 1) * (N - 1) / (N - 2)
        return b1, b1 / np.sqrt(var), G
    tab = []
    for h in (3, 5, 10):
        s = ra[ra["pos"] % h == 0].dropna(subset=[f"f{h}", "width", "z1", "up20z", "clv", "up5z"])
        e = s[f"f{h}"] - s["coin"].map(drift[h])
        for x in ("width", "z1", "clv", "body", "up20z", "up5z"):
            b1, t, G = slope_cl(s, x, e)
            tab.append({"h": h, "x": x, "n": len(s), "days": G, "slope": b1, "t_cl": t, "spearman": stats.spearmanr(s[x], e)[0]})
    out["predictors_clustered"] = pd.DataFrame(tab)
    h = 5
    s = ra[ra["pos"] % h == 0].dropna(subset=["f5", "width", "z1", "up20z"]).copy()
    s["e"] = s["f5"] - s["coin"].map(drift[5])
    s["zq"] = pd.qcut(s["z1"], 5, labels=False)
    out["z1_quint_h5"] = s.groupby("zq").agg(n=("e", "size"), mean_e=("e", "mean"), z=("z1", "mean"))
    s["uq"] = pd.qcut(s["up20z"], 5, labels=False)
    out["up20z_quint_h5"] = s.groupby("uq").agg(n=("e", "size"), mean_e=("e", "mean"), u=("up20z", "mean"))
    # narrowness on up-close days, graded
    up = s[s["z1"] > 0].copy()
    b1, t, G = slope_cl(up, "width", up["e"])
    out["upclose_width_slope_h5"] = pd.Series({"n": len(up), "slope": b1, "t": t, "days": G})
    # z1 slope by window half and by coin
    s["half"] = np.where(s["win"].str[1:].astype(int) <= 12, "w1-12", "w13-18")
    tab = []
    for (k, g) in list(s.groupby("half")) + list(s.groupby("coin")):
        if len(g) > 15:
            b1, t, G = slope_cl(g, "z1", g["e"])
            b2, t2, _ = slope_cl(g, "width", g["e"])
            tab.append({"grp": k, "n": len(g), "z1_slope": b1, "z1_t": t, "width_slope": b2, "width_t": t2, "mean_e": g["e"].mean()})
    out["by_group_h5"] = pd.DataFrame(tab)
    # whole-sample (all regimes) z1 at h5 for contrast
    a = d[d["pos"] % 5 == 0].dropna(subset=["f5", "z1"]).copy()
    a["e"] = a["f5"] - a["coin"].map(drift[5])
    b1, t, G = slope_cl(a, "z1", a["e"])
    out["all_regimes_z1_h5"] = pd.Series({"n": len(a), "slope": b1, "t": t})
    return out
