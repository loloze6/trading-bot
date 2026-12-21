def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd = r.rolling(60, min_periods=30).std()
            rngv = (b["high"] - b["low"])
            d = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "z": r / sd,
                "n1": c.shift(-1) / c - 1, "n2": c.shift(-2) / c - 1,
                "pos": (c - b["low"]) / rngv.replace(0, np.nan),
                "wid": (rngv / c) / sd,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "volrel": b["volume"] / b["volume"].rolling(20, min_periods=10).mean().shift(1),
            })
            d["grid2"] = (np.arange(len(d)) % 2) == 0
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["x1"] = D["n1"] - D["coin"].map(D.groupby("coin")["n1"].mean())
    D["x2"] = D["n2"] - D["coin"].map(D[D.grid2].groupby("coin")["n2"].mean())
    D["day"] = D["ts"].dt.floor("D")
    D["yr"] = D["ts"].dt.year
    D["lv"] = np.log(D["volrel"])

    def slope(s, xcol, ycol):
        s = s.dropna(subset=[xcol, ycol])
        s = s[np.isfinite(s[xcol])]
        x = s[xcol] - s[xcol].mean(); y = s[ycol]
        b = (x * y).sum() / (x * x).sum()
        e = y - y.mean() - b * x
        g = (x * e).groupby(s["day"]).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / (x * x).sum()
        return pd.Series({"n": len(s), "days": G, "slope": b, "t": b / se,
                          "mean%": 100 * y.mean()})

    out = {}
    ch = D[D.trend == "choppy"]
    chd = ch[ch.r < 0]
    chu = ch[ch.r > 0]
    out["choppy_down_slopes_1d"] = pd.DataFrame({
        "neg_z": slope(chd.assign(v=-chd.z), "v", "x1"),
        "log_volrel": slope(chd, "lv", "x1"),
        "low_close(1-pos)": slope(chd.assign(v=1 - chd.pos), "v", "x1"),
        "neg_z_x_volrel": slope(chd.assign(v=-chd.z * chd.volrel.clip(upper=5)), "v", "x1"),
        "width": slope(chd, "wid", "x1"),
    }).T.round(5)
    out["choppy_up_slopes_1d"] = pd.DataFrame({
        "z": slope(chu, "z", "x1"),
        "log_volrel": slope(chu, "lv", "x1"),
        "pos": slope(chu, "pos", "x1"),
    }).T.round(5)
    out["all_down_logvol_by_reg"] = D[D.r < 0].groupby("trend").apply(lambda s: slope(s, "lv", "x1")).round(5)
    out["all_logvol_signed_by_reg"] = D.assign(v=-np.sign(D.r) * D.lv).groupby("trend").apply(lambda s: slope(s, "v", "x1")).round(5)
    out["choppy_down_logvol_by_year"] = chd.groupby("yr").apply(lambda s: slope(s, "lv", "x1") if len(s) > 30 else pd.Series(dtype=float)).round(5)
    out["choppy_down_logvol_by_agit"] = chd.groupby("agit").apply(lambda s: slope(s, "lv", "x1")).round(5)
    out["choppy_calm_up_by_year"] = ch[(ch.agit == "calm") & (ch.r > 0)].groupby("yr")["x1"].agg(["count", "mean"]).round(5)
    chd2 = chd[chd.grid2]
    out["choppy_down_logvol_2d_grid"] = slope(chd2, "lv", "x2").round(5)
    # book's best/worst days: what preceded
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            dd.append(t.assign(coin=coin, win=w))
    DD = pd.concat(dd, ignore_index=True)
    bk = DD.groupby("day")["book_return"].mean().dropna()
    out["book_tail_share"] = pd.Series({
        "days": len(bk), "sum_all_bps": bk.sum() * 1e4,
        "sum_top20_bps": bk.nlargest(20).sum() * 1e4,
        "sum_bot20_bps": bk.nsmallest(20).sum() * 1e4,
        "skew": bk.skew()}).round(3)
    return out
