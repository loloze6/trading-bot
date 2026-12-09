def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").copy()
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float)
            r0 = c / c.shift(1) - 1
            r1 = c.shift(-1) / c - 1
            sd20 = r0.rolling(20).std()
            z = r0 / sd20
            dom = ts.dt.day
            dim = ts.dt.days_in_month
            pos = np.where(dom == dim, -1, np.where(dom == dim - 1, -2, np.where(dom <= 5, dom, 0)))
            v = b["volume"].astype(float)
            lv = np.log(v.replace(0, np.nan))
            vrel = lv - lv.shift(1).rolling(28, min_periods=14).mean()
            df = pd.DataFrame({"coin": coin, "win": w, "r0": r0.values, "r1": r1.values, "z": z.values,
                               "pos": pos, "vrel": vrel.values, "wd": ts.dt.weekday.values, "day": ts.dt.floor("D").values,
                               "year": ts.dt.year.values,
                               "reg": (b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)).values,
                               "fc": b["forecast"].values})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = d.groupby("coin")["r0"].mean()
    d["x0"] = d["r0"] - d["coin"].map(drift)
    d["x1"] = d["r1"] - d["coin"].map(drift)
    # volume relative to same weekday
    d["vx"] = d["vrel"] - d.groupby(["coin", "wd"])["vrel"].transform("mean")
    d["tom"] = d["pos"].isin([-1, 1, 2, 3])
    def summ(g, col):
        s = g[col].dropna()
        n = len(s)
        return pd.Series({"n": n, "mean%": s.mean() * 100 if n else np.nan,
                          "t": s.mean() / (s.std() / np.sqrt(n)) if n > 2 else np.nan})
    out = {}
    out["own-day excess return by month position"] = d.groupby("pos").apply(lambda g: summ(g, "x0"))
    out["next-day excess by month position"] = d.groupby("pos").apply(lambda g: summ(g, "x1"))
    out["volume vs weekday-usual by month position"] = d.groupby("pos").apply(lambda g: summ(g, "vx"))
    d["zb"] = pd.cut(d["z"], [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf])
    out["next-day excess by z bin x TOM"] = d.groupby(["tom", "zb"]).apply(lambda g: summ(g, "x1")).unstack(0)
    ra = d[d["reg"] == "rising agitated"]
    out["RA: next-day excess by z bin x TOM"] = ra.groupby(["tom", "zb"]).apply(lambda g: summ(g, "x1")).unstack(0)
    out["own-day excess TOM by regime"] = d[d["tom"]].groupby("reg").apply(lambda g: summ(g, "x0"))
    out["own-day excess nonTOM by regime"] = d[~d["tom"]].groupby("reg").apply(lambda g: summ(g, "x0"))
    out["TOM own-day excess by coin"] = d[d["tom"]].groupby("coin").apply(lambda g: summ(g, "x0"))
    out["TOM own-day excess by year"] = d[d["tom"]].groupby("year").apply(lambda g: summ(g, "x0"))
    # 4-day TOM cumulative return per month-turn: sum of x0 over pos -1,1,2,3 grouped by coin-turn
    t = d[d["tom"]].copy()
    t["turn"] = np.where(t["pos"] == -1, (pd.to_datetime(t["day"]) + pd.Timedelta(days=1)).dt.to_period("M").astype(str),
                         pd.to_datetime(t["day"]).dt.to_period("M").astype(str))
    agg = t.groupby(["coin", "win", "turn"])["x0"].agg(["sum", "count"])
    agg = agg[agg["count"] == 4]["sum"]
    out["4-day TOM block excess (per coin-turn)"] = pd.Series({"n": len(agg), "mean%": agg.mean() * 100,
                                                               "t": agg.mean() / (agg.std() / np.sqrt(len(agg))),
                                                               "share>0": (agg > 0).mean()})
    # cases of the backtest: fc>0
    cs = d[(d["fc"] > 0)]
    out["backtest cases next-day excess by coin"] = cs.groupby("coin").apply(lambda g: summ(g, "x1"))
    # TOM falls: own-day fall z<0 at TOM, does next-day continue? all regimes, by regime
    tf = d[d["tom"] & (d["z"] < 0)]
    out["TOM down days next-day excess by regime"] = tf.groupby("reg").apply(lambda g: summ(g, "x1"))
    tu = d[d["tom"] & (d["z"] > 0)]
    out["TOM up days next-day excess by regime"] = tu.groupby("reg").apply(lambda g: summ(g, "x1"))
    out["corr z vs next-day excess: TOM / nonTOM / RA-TOM"] = pd.Series({
        "TOM": d[d["tom"]][["z", "x1"]].dropna().corr().iloc[0, 1],
        "nonTOM": d[~d["tom"]][["z", "x1"]].dropna().corr().iloc[0, 1],
        "RA TOM": ra[ra["tom"]][["z", "x1"]].dropna().corr().iloc[0, 1],
        "RA nonTOM": ra[~ra["tom"]][["z", "x1"]].dropna().corr().iloc[0, 1]})
    return out
