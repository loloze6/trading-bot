def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            n = len(b)
            pr1 = c / c.shift(1) - 1
            vr = v / pd.concat([v.shift(7 * k) for k in range(1, 13)], axis=1).mean(axis=1)
            vol20 = pr1.rolling(20).std()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(n),
                "day": ts.dt.floor("D"), "year": ts.dt.year, "dom": ts.dt.day,
                "nextday1": (ts + pd.Timedelta(days=1)).dt.day == 1,
                "r1": c.shift(-1) / c - 1, "r2": c.shift(-2) / c - 1, "r4": c.shift(-4) / c - 1,
                "pr1": pr1, "vr": vr, "z1": pr1 / vol20,
                "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 4):
        d["x%d" % h] = d["r%d" % h] - d.groupby("coin")["r%d" % h].transform("mean")
    out = {}

    def ct(g, col):
        s = g[[col, "day"]].dropna()
        if len(s) < 5: return pd.Series({"n": len(s), "days": s["day"].nunique(), "mean_bps": np.nan, "t_day": np.nan})
        m = s[col].mean()
        dev = (s[col] - m).groupby(s["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(s)
        return pd.Series({"n": len(s), "days": s["day"].nunique(), "mean_bps": m * 1e4, "t_day": m / se})

    d["vrq"] = pd.qcut(d["vr"], 5, labels=False)
    d["z1q"] = pd.qcut(d["z1"], 5, labels=False)
    dn = d[d["pr1"] < 0]
    out["down days: next-day x by vr quintile (day-clustered)"] = dn.groupby("vrq").apply(lambda g: ct(g, "x1")).round(2)
    out["up days: next-day x by vr quintile"] = d[d["pr1"] > 0].groupby("vrq").apply(lambda g: ct(g, "x1")).round(2)
    # graded: z1 quintile x heavy volume
    d["heavy"] = d["vrq"] >= 3
    out["next-day x by z1q x heavy"] = d.groupby(["heavy", "z1q"]).apply(lambda g: ct(g, "x1")).round(2)
    # horizons on grid for down heavy
    for h in (2, 4):
        g = d[d["pos"] % h == 0]
        out["down & vrq4: %dd x on grid" % h] = ct(g[(g["pr1"] < 0) & (g["vrq"] == 4)], "x%d" % h).round(2).to_frame().T
    sel = d[(d["pr1"] < 0) & (d["vrq"] == 4)]
    out["down & vrq4 by regime"] = sel.groupby(["trend", "agit"]).apply(lambda g: ct(g, "x1")).round(2)
    out["down & vrq4 by year"] = sel.groupby("year").apply(lambda g: ct(g, "x1")).round(2)
    out["down & vrq4 by coin"] = sel.groupby("coin").apply(lambda g: ct(g, "x1")).round(2)
    # graded score: -z1 * vr on down days, quintiles
    dn = d[d["pr1"] < 0].copy()
    dn["score"] = -dn["z1"] * dn["vr"]
    dn["sq"] = pd.qcut(dn["score"], 5, labels=False)
    out["down days: next-day x by (-z1*vr) quintile"] = dn.groupby("sq").apply(lambda g: ct(g, "x1")).round(2)
    # turn of month volume ratio, day-clustered differences
    d["tom"] = d["nextday1"] | d["dom"].isin([1, 2, 3])
    d["lvr"] = np.log(d["vr"])
    out["log vr: tom vs other by year"] = d.groupby(["year", "tom"])["lvr"].mean().unstack().round(3)
    out["tom x1 day-clustered"] = d.groupby("tom").apply(lambda g: ct(g, "x1")).round(2)
    out["day-of-month 9 and 20 clustered"] = d[d["dom"].isin([3, 5, 9, 12, 20])].groupby("dom").apply(lambda g: ct(g, "x1")).round(2)
    return out
