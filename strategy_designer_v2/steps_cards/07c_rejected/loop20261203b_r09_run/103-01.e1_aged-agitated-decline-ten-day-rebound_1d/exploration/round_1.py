def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [3, 5, 10, 20]
    rows = []
    coins_info = []
    for coin, wins in data["bars"].items():
        # coin mean returns per horizon over all windows, grid
        means = {}
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            means[h] = np.mean(rs) if rs else np.nan
        nfa = 0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            nfa += fa.sum()
            age = np.zeros(len(b))
            run = 0
            for i in range(len(b)):
                run = run + 1 if fa[i] else 0
                age[i] = run
            raw = b.get("debug_info.components.stretch_age.last_history_value")
            raw = raw.values if raw is not None else np.full(len(b), np.nan)
            ret20 = pd.Series(c).pct_change(20).values
            ret5 = pd.Series(c).pct_change(5).values
            low20 = pd.Series(c).rolling(20, min_periods=1).min().values
            dlow = np.array([i - (max(0, i - 19) + int(np.argmin(c[max(0, i - 19):i + 1]))) for i in range(len(c))])
            for i in range(len(b)):
                if not fa[i]:
                    continue
                r = {"coin": coin, "w": w, "pos": i, "age": age[i], "raw": raw[i],
                     "ret20": ret20[i], "ret5": ret5[i], "dlow": dlow[i],
                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year}
                for h in H:
                    if i + h < len(c):
                        r[f"x{h}"] = c[i + h] / c[i] - 1 - means[h]
                    else:
                        r[f"x{h}"] = np.nan
                    r[f"g{h}"] = (i % h == 0)
                rows.append(r)
        coins_info.append({"coin": coin, "windows": len(wins), "fa_days": nfa})
    df = pd.DataFrame(rows)
    out["coins"] = pd.DataFrame(coins_info)
    out["raw_vs_age_corr"] = float(df[["raw", "age"]].dropna().corr().iloc[0, 1]) if df["raw"].notna().sum() > 5 else "na"
    df["agev"] = df["raw"].where(df["raw"].notna(), df["age"])
    # by age tercile and horizon, grid samples
    res = []
    for h in H:
        g = df[df[f"g{h}"] & df[f"x{h}"].notna()].copy()
        if len(g) < 6:
            continue
        g["q"] = pd.qcut(g["agev"].rank(method="first"), 3, labels=["young", "mid", "old"])
        for q, s in g.groupby("q"):
            x = s[f"x{h}"]
            res.append({"h": h, "q": q, "n": len(x), "mean%": 100 * x.mean(),
                        "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 1 else np.nan,
                        "age_med": s["agev"].median()})
        res.append({"h": h, "q": "corr_age", "n": len(g), "mean%": np.nan,
                    "t": stats.spearmanr(g["agev"], g[f"x{h}"])[0], "age_med": np.nan})
    out["by_age_tercile"] = pd.DataFrame(res)
    # all-bars (overlapping, info) correlations with age, depth, dlow at 10
    g = df[df["g10"] & df["x10"].notna()]
    cr = {}
    for v in ["agev", "ret20", "ret5", "dlow"]:
        s = g[[v, "x10"]].dropna()
        cr[v] = stats.spearmanr(s[v], s["x10"])[0] if len(s) > 5 else np.nan
    out["spearman_x10_grid"] = pd.Series(cr)
    # by coin, by year at h=10 and h=5
    for h in [5, 10]:
        g = df[df[f"g{h}"] & df[f"x{h}"].notna()]
        out[f"by_coin_h{h}"] = g.groupby("coin")[f"x{h}"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100)
        out[f"by_year_h{h}"] = g.groupby("year")[f"x{h}"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100)
    # depth terciles at h10 (ret20)
    g = df[df["g10"] & df["x10"].notna() & df["ret20"].notna()].copy()
    if len(g) > 6:
        g["q"] = pd.qcut(g["ret20"].rank(method="first"), 3, labels=["deep", "mid", "shallow"])
        out["by_ret20_h10"] = g.groupby("q")["x10"].agg(["count", "mean", "std"])
    g = df[df["g5"] & df["x5"].notna() & df["ret5"].notna()].copy()
    if len(g) > 6:
        g["q"] = pd.qcut(g["ret5"].rank(method="first"), 3, labels=["deep", "mid", "shallow"])
        out["by_ret5_h5"] = g.groupby("q")["x5"].agg(["count", "mean", "std"])
    out["age_dist"] = df["agev"].describe()
    return out
