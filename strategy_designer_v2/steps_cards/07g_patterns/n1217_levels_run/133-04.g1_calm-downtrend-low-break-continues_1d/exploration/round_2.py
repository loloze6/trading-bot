def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); lo = b["low"].astype(float); hi = b["high"].astype(float)
            n = len(b)
            fwd = c.shift(-H) / c - 1
            r20 = c / c.shift(20) - 1
            r1 = c / c.shift(1) - 1
            vol20 = r1.rolling(20).std()
            lo90 = lo.shift(1).rolling(90, min_periods=60).min()
            hi90 = hi.shift(1).rolling(90, min_periods=60).max()
            # touches: prior 90 days whose low came within 3% of that 90-day low (excluding the day of the min itself counted once)
            tl = np.full(n, np.nan); th = np.full(n, np.nan)
            lv = lo.values; hv = hi.values
            for t in range(60, n):
                a = max(0, t - 90)
                m = lv[a:t].min(); M = hv[a:t].max()
                tl[t] = np.sum(lv[a:t] <= m * 1.03)
                th[t] = np.sum(hv[a:t] >= M * 0.97)
            ts = pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({
                "coin": coin, "win": w, "day": ts.dt.floor("D"), "fwd": fwd, "r20": r20,
                "bdep": (c / lo90 - 1), "udep": (c / hi90 - 1), "tl": tl, "th": th,
                "fc": b["forecast"].astype(float), "vol20": vol20,
                "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                "trend": b["regime_trend"].astype(str),
                "grid": (np.arange(n) % H == 0)}))
    d = pd.concat(rows, ignore_index=True)
    g = d[d["grid"] & d["fwd"].notna()].copy()
    drift = g.groupby("coin")["fwd"].mean()
    g["ux"] = g["fwd"] - g["coin"].map(drift)

    def ct(x, days):
        s = pd.Series(x.values - x.mean(), index=days.values).groupby(level=0).sum()
        K = len(s)
        se = np.sqrt((s ** 2).sum() * K / max(K - 1, 1)) / len(x)
        return pd.Series({"n": len(x), "days": K, "mean%": 100 * x.mean(), "t_day": x.mean() / se if se > 0 else np.nan})

    out = {}
    out["by regime, day-clustered"] = g.groupby("reg").apply(lambda s: ct(s["ux"], s["day"])).round(3)
    # below prior 90d low, by regime and touch count
    br = g[g["bdep"] < 0].copy()
    br["tbin"] = pd.cut(br["tl"], [0, 2, 4, 100])
    out["below 90d low: by trend x touches"] = br.groupby(["trend", "tbin"]).apply(lambda s: ct(s["ux"], s["day"])).round(3)
    ub = g[g["udep"] > 0].copy()
    ub["tbin"] = pd.cut(ub["th"], [0, 2, 4, 100])
    out["above 90d high: by trend x touches"] = ub.groupby(["trend", "tbin"]).apply(lambda s: ct(s["ux"], s["day"])).round(3)
    # within falling calm: grading by r20 terciles and by depth scaled by vol
    fc = g[g["reg"] == "falling calm"].copy()
    fc["r20s"] = fc["r20"] / (fc["vol20"] * np.sqrt(20))
    fc["q"] = pd.qcut(fc["r20s"], 3, labels=False)
    out["FC by scaled 20d return tercile"] = fc.groupby("q").apply(lambda s: ct(s["ux"], s["day"])).round(3)
    fc["fq"] = pd.cut(fc["fc"], [-21, -5, -0.01, 0.01])
    out["FC by forecast group"] = fc.groupby("fq").apply(lambda s: ct(s["ux"], s["day"])).round(3)
    out["FC by window"] = fc.groupby("win")["ux"].agg(["count", "mean"]).assign(mean=lambda x: 100 * x["mean"]).round(2)
    out["FC by coin"] = fc.groupby("coin").apply(lambda s: ct(s["ux"], s["day"])).round(3)
    return out
