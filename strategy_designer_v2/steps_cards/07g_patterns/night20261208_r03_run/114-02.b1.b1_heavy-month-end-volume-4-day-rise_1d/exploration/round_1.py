def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            n = len(b)
            r1 = c.shift(-1) / c - 1
            r4 = c.shift(-4) / c - 1
            pr1 = c / c.shift(1) - 1
            pr5 = c / c.shift(5) - 1
            # volume vs same weekday past 12 weeks
            vr = v / pd.concat([v.shift(7 * k) for k in range(1, 13)], axis=1).mean(axis=1)
            vol20 = pr1.rolling(20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(n),
                "dom": ts.dt.day, "wd": ts.dt.weekday, "year": ts.dt.year,
                "nextday1": (ts + pd.Timedelta(days=1)).dt.day == 1,
                "r1": r1, "r4": r4, "pr1": pr1, "pr5": pr5, "vr": vr,
                "z1": pr1 / vol20, "z5": pr5 / (vol20 * np.sqrt(5)),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu1 = d.groupby("coin")["r1"].transform("mean")
    d["x1"] = d["r1"] - mu1
    out = {}

    def summ(g, col="x1"):
        s = g[col].dropna()
        return pd.Series({"n": len(s), "mean_bps": s.mean() * 1e4,
                          "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})

    # next-day excess return by day of month of the decision close
    out["next-day excess by day of month"] = d.groupby("dom").apply(summ).round(2)
    # turn-of-month window: decision close on last day, or days 1-3
    d["tom"] = d["nextday1"] | d["dom"].isin([1, 2, 3])
    out["tom vs other"] = d.groupby("tom").apply(summ).round(2)
    out["tom by trend"] = d.groupby(["trend", "tom"]).apply(summ).round(2)
    out["next-day excess by weekday"] = d.groupby("wd").apply(summ).round(2)
    # after large moves: quintiles of z1 overall
    d["z1q"] = pd.qcut(d["z1"], 5, labels=False)
    out["next-day excess by past-day z quintile"] = d.groupby("z1q").apply(summ).round(2)
    d["z5q"] = pd.qcut(d["z5"], 5, labels=False)
    # 4-day grid for z5
    g4 = d[d["pos"] % 4 == 0].copy()
    g4["x4"] = g4["r4"] - g4.groupby("coin")["r4"].transform("mean")
    out["4d excess by past-5d z quintile x trend"] = g4.groupby(["trend", "z5q"]).apply(lambda g: summ(g, "x4")).round(2)
    # volume ratio quintile, all days, next day
    d["vrq"] = pd.qcut(d["vr"], 5, labels=False)
    out["next-day excess by volume ratio quintile"] = d.groupby("vrq").apply(summ).round(2)
    out["4d excess by vr quintile (grid)"] = g4.assign(vrq=pd.qcut(g4["vr"], 5, labels=False)).groupby("vrq").apply(lambda g: summ(g, "x4")).round(2)
    # volume ratio on turn of month days vs others
    out["vr mean tom vs other"] = d.groupby("tom")["vr"].describe()[["count", "mean", "50%"]].round(3)
    # vol ratio x sign of day's move, next day
    d["up"] = d["pr1"] > 0
    out["next-day by vr quintile x up day"] = d.groupby(["up", "vrq"]).apply(summ).round(2)
    out["next-day by regime"] = d.groupby(["trend", "agit"]).apply(summ).round(2)
    return out
