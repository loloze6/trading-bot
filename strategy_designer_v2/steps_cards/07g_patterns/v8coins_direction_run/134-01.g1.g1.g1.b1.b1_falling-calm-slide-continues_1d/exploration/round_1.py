def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    drift = {}
    usual = {}
    for coin, wins in data["bars"].items():
        nonov = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                nonov.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(nonov) if nonov else np.nan
        usual[coin] = np.std(nonov, ddof=1) if len(nonov) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z1 = r1 / sd
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            r2 = c / c.shift(2) - 1
            slide = r2 / (sd.shift(2) * np.sqrt(2))
            z1lag2 = z1.shift(2)
            ret5 = c / c.shift(5) - 1
            ret5z = ret5 / (sd * np.sqrt(5))
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "cell": np.arange(len(b)) // H,
                "z1": z1, "z1lag2": z1lag2, "slide": slide, "ret5z": ret5z,
                "fwd": fwd, "fwd1": fwd1,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday.values,
                "alloc": b["postRebalance_current_allocation"].values,
            })
            df["fwdx"] = df["fwd"] - drift[coin]
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["reg"] = d["trend"].astype(str) + " " + d["agit"].astype(str)
    out = {}

    def summ(sub, sign=1.0, col="fwdx"):
        # first case per grid cell
        sub = sub.dropna(subset=[col]).groupby(["coin", "win", "cell"]).head(1)
        v = sign * sub[col]
        n = len(v)
        if n < 2:
            return pd.Series({"n": n, "mean": v.mean() if n else np.nan, "t": np.nan})
        return pd.Series({"n": n, "mean": v.mean(), "t": v.mean() / (v.std(ddof=1) / np.sqrt(n))})

    sf = d[d["z1lag2"] <= -2]
    # 1: sharp fall then slide vs bounce by regime (short-side, drift-adjusted)
    res = {}
    for reg, g in sf.groupby("reg"):
        res[(reg, "slide<0")] = summ(g[g["slide"] < 0], -1)
        res[(reg, "bounce>=0")] = summ(g[g["slide"] >= 0], -1)
    out["sharpfall_slide_vs_bounce_short_by_regime"] = pd.DataFrame(res).T

    # 2: sharp 1-day fall itself (event day), next 10 days, long side, by regime
    res = {}
    for reg, g in d[d["z1"] <= -2].groupby("reg"):
        res[reg] = summ(g, 1)
    out["sharp_fall_day_long_by_regime"] = pd.DataFrame(res).T
    res = {}
    for reg, g in d[d["z1"] >= 2].groupby("reg"):
        res[reg] = summ(g, 1)
    out["sharp_rise_day_long_by_regime"] = pd.DataFrame(res).T

    # 3: 5-day scaled return quintile, forward 10d drift-adjusted (long side), by regime
    d["q5"] = pd.qcut(d["ret5z"], 5, labels=False, duplicates="drop")
    res = {}
    for (reg, q), g in d.groupby(["reg", "q5"]):
        res[(reg, int(q))] = summ(g, 1)
    out["ret5z_quintile_by_regime_long"] = pd.DataFrame(res).T

    # 4: falling calm, slide depth terciles among sharp falls with slide<0
    fc = sf[(sf["reg"] == "falling calm") & (sf["slide"] < 0)].copy()
    if len(fc) > 6:
        fc["t3"] = pd.qcut(fc["slide"], 3, labels=["deep", "mid", "shallow"])
        out["fc_slide_tercile_short"] = fc.groupby("t3").apply(lambda g: summ(g, -1))

    # 5: weekday next-day return by regime agitation (all bars, daily, drift not removed)
    wk = d.dropna(subset=["fwd1"]).groupby(["agit", "wd"])["fwd1"].agg(["count", "mean", "std"])
    wk["t"] = wk["mean"] / (wk["std"] / np.sqrt(wk["count"]))
    out["weekday_next_day_by_agitation"] = wk

    # 6: book: position days' next-day return, held vs not
    out["coins_drift_10d"] = pd.Series(drift)
    out["regime_share"] = d["reg"].value_counts(normalize=True)
    return out
