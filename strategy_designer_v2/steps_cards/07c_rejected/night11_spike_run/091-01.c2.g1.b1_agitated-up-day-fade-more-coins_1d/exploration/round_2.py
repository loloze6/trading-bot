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
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "r1": r1, "r60": c / c.shift(60) - 1, "r30": c / c.shift(30) - 1,
                               "sd30": r1.rolling(30).std(),
                               "hi": b["high"].astype(float), "lo": b["low"].astype(float),
                               "op": b["open"].astype(float), "cl": c})
            df["z"] = df["r1"] / df["sd30"].shift(1)
            df["clpos"] = (df["cl"] - df["lo"]) / (df["hi"] - df["lo"])
            col = "debug_info.components.agitation.last_history_value"
            df["agit"] = pd.to_numeric(b[col], errors="coerce").values if col in b else np.nan
            df["regime"] = b["regime"].values
            for h in [1, 2, 3]:
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"g{h}"] = (df["pos"] % h == 0)
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for h in [1, 2, 3]:
        dr = d[d[f"g{h}"]].groupby("coin")[f"f{h}"].mean()
        d[f"u{h}"] = d[f"f{h}"] - d["coin"].map(dr)
    def dayt(s, col):
        s = s.dropna(subset=[col])
        g = s.groupby("day")[col].sum()
        n = len(s); m = s[col].mean()
        se = np.sqrt((g - g.index.map(s.groupby("day").size()).values * m).pow(2).sum()) / n
        return pd.Series({"n": n, "days": len(g), "mean": m, "t_day": m / se if se > 0 else np.nan})
    out = {}
    up = d[(d["r60"] < -0.10) & (d["r1"] > 0)].copy()
    # recorded agitation quintiles (regime bars)
    a = up.dropna(subset=["agit"]).copy()
    out["agit_recorded_count"] = len(a)
    if len(a) > 20:
        a["aq"] = pd.qcut(a["agit"].rank(method="first"), 5, labels=False)
        out["h1_by_agit_q"] = a.groupby("aq").apply(lambda s: dayt(s, "u1")).assign(agit_mean=a.groupby("aq")["agit"].mean())
    out["h1_fall_up_dayt"] = dayt(up, "u1")
    # depth of 30d fall terciles
    up["dq"] = pd.qcut(up["r30"], 3, labels=False)
    out["h1_by_r30_tercile"] = up.groupby("dq").apply(lambda s: dayt(s, "u1")).assign(r30=up.groupby("dq")["r30"].mean())
    # close position in day's range
    up["cq"] = pd.qcut(up["clpos"], 3, labels=False)
    out["h1_by_closepos_tercile"] = up.groupby("cq").apply(lambda s: dayt(s, "u1")).assign(cp=up.groupby("cq")["clpos"].mean())
    # day-by-day path after rise: next day1, day2 (separate), day3 (separate) returns, all falling up days (overlap allowed but reported per step)
    for k in [1, 2, 3]:
        up[f"s{k}"] = d.loc[up.index].groupby(["coin", "w"]).apply(lambda x: x["cl"]).values * 0  # placeholder
    path = []
    for (coin, w), b in d.groupby(["coin", "w"]):
        rr = b["r1"].shift(-1)
        for k in [1, 2, 3]:
            m = b["r1"].shift(-k)
            sel = (b["r60"] < -0.1) & (b["r1"] > 0)
            for v in m[sel].dropna():
                path.append({"k": k, "ret": v})
    p = pd.DataFrame(path)
    out["path_next_days"] = p.groupby("k")["ret"].agg(["count", "mean", "std"]).assign(t=lambda x: x["mean"] / (x["std"] / np.sqrt(x["count"])))
    # comparison: up days not falling, h1
    nf = d[(d["r60"] >= -0.10) & (d["r1"] > 0)]
    out["h1_notfall_up"] = dayt(nf, "u1")
    out["h1_fall_up_by_window_sign"] = up.groupby("w")["u1"].mean().apply(np.sign).value_counts()
    return out
