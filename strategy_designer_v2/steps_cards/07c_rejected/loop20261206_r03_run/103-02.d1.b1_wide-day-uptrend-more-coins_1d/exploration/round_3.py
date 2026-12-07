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
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (c - b["low"]) / rng
            b["up5z"] = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            b["up20"] = c / c.shift(20) - 1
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
    out = {}
    tab = []
    for h in (5, 10):
        for off in range(h):
            s = ra[(ra["pos"] - off) % h == 0].dropna(subset=[f"f{h}", "width", "z1", "up5z", "clv"]).copy()
            e = s[f"f{h}"] - s["coin"].map(drift[h])
            s["e"] = e
            bw, tw, G = slope_cl(s, "width", e)
            bu, tu, _ = slope_cl(s, "up5z", e)
            up = s[s["z1"] > 0]
            bwu, twu, _ = slope_cl(up, "width", up["e"])
            dn = s[s["z1"] <= 0]
            bwd, twd, _ = slope_cl(dn, "width", dn["e"])
            q = pd.qcut(s["width"], 5, labels=False)
            tab.append({"h": h, "off": off, "n": len(s), "width_slope": bw, "width_t": tw,
                        "up5z_t": tu, "upclose_width_t": twu, "downclose_width_t": twd,
                        "q0": s["e"][q == 0].mean(), "q4": s["e"][q == 4].mean(), "mean_e": e.mean()})
    out["by_grid_offset"] = pd.DataFrame(tab)
    # widest-quintile up-close days with high close vs rest, offset 0 h5
    s = ra[ra["pos"] % 5 == 0].dropna(subset=["f5", "width", "z1", "clv"]).copy()
    s["e"] = s["f5"] - s["coin"].map(drift[5])
    s["wq"] = pd.qcut(s["width"], 5, labels=False)
    s["grp"] = np.where((s["wq"] == 4) & (s["z1"] > 0), "wide_up", np.where(s["wq"] == 4, "wide_down", "other"))
    out["wide_groups_h5"] = s.groupby("grp")["e"].agg(["mean", "count", "std"])
    s["pos_up20"] = s["up20"] > 0
    out["wq_x_up20_h5"] = s.pivot_table(index="wq", columns="pos_up20", values="e", aggfunc=["mean", "count"])
    return out
