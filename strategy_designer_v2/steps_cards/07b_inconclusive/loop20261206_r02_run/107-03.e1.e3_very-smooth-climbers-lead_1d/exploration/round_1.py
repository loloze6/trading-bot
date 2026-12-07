def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        # holding mean per horizon over all windows
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            r1 = pd.Series(c).pct_change()
            up = (r1 > 0).astype(float).where(r1.notna())
            upshare20 = up.rolling(20).mean().values
            ret20 = (pd.Series(c) / pd.Series(c).shift(20) - 1).values
            vol20 = r1.rolling(20).std().values
            raw = b.get("debug_info.components.smooth_rise.last_history_value")
            raw = raw.values if raw is not None else np.full(n, np.nan)
            for i in range(0, n, 5):
                d = {"coin": coin, "w": w, "i": i,
                     "rc": (b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "calm"),
                     "fc": float(b["forecast"].iloc[i]), "raw": raw[i],
                     "up20": upshare20[i], "ret20": ret20[i],
                     "ratio": ret20[i] / (vol20[i] * np.sqrt(20)) if vol20[i] and vol20[i] > 0 else np.nan,
                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                     "day": i}
                for h in (1, 3, 5, 10, 20):
                    d[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    for h in (1, 3, 5, 10, 20):
        df[f"x{h}"] = df[f"f{h}"] - df.groupby("coin")[f"f{h}"].transform("mean")
    rc = df[df.rc].copy()
    pos = rc[rc.fc > 0].copy()
    out = {}
    def slope(d, x, y):
        d = d[[x, y]].dropna()
        if len(d) < 10: return (np.nan, np.nan, len(d))
        r = stats.linregress(d[x], d[y]); return (r.slope, r.slope / r.stderr, len(d))
    res = []
    for h in (1, 3, 5, 10, 20):
        res.append({"h": h, "pos_mean_x": pos[f"x{h}"].mean(), "pos_t": stats.ttest_1samp(pos[f"x{h}"].dropna(), 0).statistic,
                    "pos_n": pos[f"x{h}"].notna().sum(),
                    "slope_fc_t": slope(pos, "fc", f"x{h}")[1],
                    "rc_all_slope_ratio_t": slope(rc, "ratio", f"x{h}")[1],
                    "rc_all_slope_up20_t": slope(rc, "up20", f"x{h}")[1],
                    "rc_all_slope_ret20_t": slope(rc, "ret20", f"x{h}")[1]})
    out["by horizon"] = pd.DataFrame(res)
    pos["q"] = pd.qcut(pos["fc"], 5, labels=False, duplicates="drop")
    out["pos by forecast quintile x5"] = pos.groupby("q").agg(n=("x5", "count"), fc=("fc", "mean"), x5=("x5", "mean"), x10=("x10", "mean"), ratio=("ratio", "mean"), up20=("up20", "mean"))
    rc["uq"] = pd.qcut(rc["up20"], 5, labels=False, duplicates="drop")
    out["rc by up-share quintile"] = rc.groupby("uq").agg(n=("x5", "count"), up20=("up20", "mean"), ret20=("ret20", "mean"), x5=("x5", "mean"), x10=("x10", "mean"), x20=("x20", "mean"))
    # partial: up20 controlling for ret20
    import numpy.linalg as la
    part = []
    for h in (5, 10, 20):
        d = rc[["up20", "ret20", f"x{h}"]].dropna()
        X = np.column_stack([np.ones(len(d)), d.up20, d.ret20]); y = d[f"x{h}"].values
        beta, *_ = la.lstsq(X, y, rcond=None); e = y - X @ beta
        s2 = e @ e / (len(d) - 3); cov = s2 * la.inv(X.T @ X)
        part.append({"h": h, "b_up20": beta[1], "t_up20": beta[1] / np.sqrt(cov[1, 1]), "b_ret20": beta[2], "t_ret20": beta[2] / np.sqrt(cov[2, 2]), "n": len(d)})
    out["rc partial up20 | ret20"] = pd.DataFrame(part)
    out["pos by coin"] = pos.groupby("coin").agg(n=("x5", "count"), x5=("x5", "mean"), corr=("fc", lambda s: np.nan))
    cc = []
    for coin, g in pos.groupby("coin"):
        cc.append({"coin": coin, "n": g.x5.notna().sum(), "x5": g.x5.mean(), "slope_t": slope(g, "fc", "x5")[1]})
    out["pos by coin"] = pd.DataFrame(cc)
    yy = []
    for y, g in pos.groupby("year"):
        yy.append({"year": y, "n": g.x5.notna().sum(), "x5": g.x5.mean(), "slope_t": slope(g, "fc", "x5")[1]})
    out["pos by year"] = pd.DataFrame(yy)
    out["rc grid n, pos n"] = f"{len(rc)}, {len(pos)}"
    return out
