def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "r1": r1, "r60": c / c.shift(60) - 1,
                               "r30": c / c.shift(30) - 1,
                               "sd30": r1.rolling(30).std()})
            df["sd365m"] = df["sd30"].rolling(365, min_periods=91).mean()
            df["agit"] = df["sd30"] / df["sd365m"]
            df["z"] = df["r1"] / df["sd30"].shift(1)
            df["regime"] = b["regime"].values
            df["fc"] = b["forecast"].values
            for h in [1, 2, 3, 5]:
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"g{h}"] = (df["pos"] % h == 0)
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = {}
    for h in [1, 2, 3, 5]:
        g = d[d[f"g{h}"]].dropna(subset=[f"f{h}"])
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in [1, 2, 3, 5]:
        d[f"u{h}"] = d[f"f{h}"] - d["coin"].map(drift[h])
    out = {}
    fall = d[(d["r60"] < -0.10)]
    up = fall[fall["r1"] > 0].copy()
    # by horizon: unusual move of coin (long sign) for falling up days, vs falling down days
    res = []
    for h in [1, 2, 3, 5]:
        for name, sub in [("fall_up", up), ("fall_down", fall[fall["r1"] <= 0]), ("all", d)]:
            s = sub[sub[f"g{h}"]][f"u{h}"].dropna()
            res.append({"h": h, "set": name, "n": len(s), "mean_u": s.mean(),
                        "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    out["by_horizon"] = pd.DataFrame(res)
    # by rise size in usual moves quintile, falling up days
    up["zq"] = pd.qcut(up["z"], 5, labels=False, duplicates="drop")
    res = []
    for h in [1, 2, 3, 5]:
        s = up[up[f"g{h}"]].dropna(subset=[f"u{h}", "zq"])
        gg = s.groupby("zq")[f"u{h}"].agg(["count", "mean", "std"])
        gg["t"] = gg["mean"] / (gg["std"] / np.sqrt(gg["count"]))
        gg["h"] = h
        gg["zmean"] = s.groupby("zq")["z"].mean()
        res.append(gg.reset_index())
    out["up_by_z_quintile"] = pd.concat(res)
    # agitation quintile, h1
    up["aq"] = pd.qcut(up["agit"], 5, labels=False, duplicates="drop")
    res = []
    for h in [1, 3]:
        s = up[up[f"g{h}"]].dropna(subset=[f"u{h}", "aq"])
        gg = s.groupby("aq")[f"u{h}"].agg(["count", "mean", "std"])
        gg["t"] = gg["mean"] / (gg["std"] / np.sqrt(gg["count"]))
        gg["h"] = h
        res.append(gg.reset_index())
    out["up_by_agit_quintile"] = pd.concat(res)
    # by coin and by year, h1 and h3
    for h in [1, 3]:
        s = up[up[f"g{h}"]].dropna(subset=[f"u{h}"])
        gc = s.groupby("coin")[f"u{h}"].agg(["count", "mean", "std"])
        gc["t"] = gc["mean"] / (gc["std"] / np.sqrt(gc["count"]))
        out[f"up_by_coin_h{h}"] = gc
        gy = s.groupby("year")[f"u{h}"].agg(["count", "mean", "std"])
        gy["t"] = gy["mean"] / (gy["std"] / np.sqrt(gy["count"]))
        out[f"up_by_year_h{h}"] = gy
    # big rises: z > 2 vs rest, falling, h 1..5 ; and in non-falling
    res = []
    for h in [1, 2, 3, 5]:
        for nm, sub in [("fall_z>2", up[up["z"] > 2]), ("fall_0<z<=1", up[(up["z"] <= 1)]),
                        ("notfall_z>2", d[(d["r60"] >= -0.10) & (d["z"] > 2)]),
                        ("fall_z<-2", fall[fall["z"] < -2])]:
            s = sub[sub[f"g{h}"]][f"u{h}"].dropna()
            res.append({"h": h, "set": nm, "n": len(s), "mean_u": s.mean(),
                        "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    out["extremes"] = pd.DataFrame(res)
    # correlation z vs fwd among falling up days
    res = []
    for h in [1, 2, 3, 5]:
        s = up[up[f"g{h}"]].dropna(subset=[f"u{h}", "z"])
        r, p = stats.spearmanr(s["z"], s[f"u{h}"])
        res.append({"h": h, "n": len(s), "spearman": r, "p": p})
    out["z_rank_corr"] = pd.DataFrame(res)
    out["share_falling"] = float((d["r60"] < -0.1).mean())
    return out
