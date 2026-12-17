def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r4 = c / c.shift(4) - 1
            sc = r4.abs().rolling(720, min_periods=200).mean()
            plain = -r4 / sc
            raw = b["debug_info.components.quiet_rev.last_history_value"].astype(float)
            ratio = raw / plain
            for h in (2, 4, 6, 8, 12):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                rows.append(pd.DataFrame({"coin": coin, "w": w, "h": h, "fwd": fwd.iloc[idx].values,
                    "plain": plain.iloc[idx].values, "raw": raw.iloc[idx].values, "ratio": ratio.iloc[idx].values,
                    "trend": b["regime_trend"].iloc[idx].values}))
    df = pd.concat(rows)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df = df.replace([np.inf, -np.inf], np.nan).dropna(subset=["ex", "plain", "raw"])
    df = df[df["ratio"] > 0]

    def two(g):
        if len(g) < 100: return pd.Series({"n": len(g)})
        X = np.column_stack([np.ones(len(g)), g["raw"], g["plain"]])
        y = g["ex"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ beta
        s2 = res @ res / (len(y) - 3)
        cov = s2 * np.linalg.inv(X.T @ X)
        se = np.sqrt(np.diag(cov))
        return pd.Series({"n": len(g), "t_raw": beta[1] / se[1], "t_plain": beta[2] / se[2]})

    def sl(g, x="plain"):
        if len(g) < 30: return pd.Series({"n": len(g)})
        r = stats.linregress(g[x], g["ex"])
        return pd.Series({"n": len(g), "slope_bp": r.slope * 1e4, "t": r.slope / r.stderr})

    out = {}
    out["two_var_by_h"] = df.groupby("h").apply(two)
    out["main_raw_by_h"] = df.groupby("h").apply(lambda g: sl(g, "raw"))
    d4 = df[df.h == 4].copy()
    d4["quiet_q"] = d4.groupby("coin")["ratio"].transform(lambda s: pd.qcut(s, 4, labels=False))
    d4["side"] = np.where(d4["plain"] > 0, "after_fall", "after_rise")
    out["h4_quiet_by_side"] = d4.groupby(["side", "quiet_q"]).apply(sl)
    out["h4_two_var_by_side"] = d4.groupby("side").apply(two)
    out["h4_two_var_by_trend"] = d4.groupby("trend").apply(two)
    out["h4_two_var_by_coin"] = d4.groupby("coin").apply(two)
    out["h4_two_var_by_window_half"] = d4.groupby(d4["w"].str[1:].astype(int) > 12).apply(two)
    return out
