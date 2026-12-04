def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    allret = {h: [] for h in (3, 5, 10, 20)}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            age = np.zeros(n)
            run = 0
            for i in range(n):
                run = run + 1 if fa[i] else 0
                age[i] = run
            rawage = b.get("debug_info.components.stretch_age.last_history_value")
            # depth: close vs 60-day max within window
            mx = pd.Series(c).rolling(60, min_periods=20).max().values
            depth = c / mx - 1
            mn = pd.Series(c).rolling(60, min_periods=1).min().values
            # days since last 60d low
            since = np.full(n, np.nan)
            last = None
            for i in range(n):
                if c[i] <= mn[i]:
                    last = i
                since[i] = i - last if last is not None else np.nan
            ret5 = pd.Series(c).pct_change(5).values
            for h in (3, 5, 10, 20):
                for i in range(0, n - h, h):
                    allret[h].append(c[i + h] / c[i] - 1)
            for i in range(n):
                if not fa[i]:
                    continue
                r = {"coin": coin, "w": w, "i": i, "age": age[i],
                     "rawage": rawage.iloc[i] if rawage is not None else np.nan,
                     "fc": b["forecast"].iloc[i], "depth": depth[i],
                     "since": since[i], "ret5": ret5[i], "year": pd.Timestamp(b["timestamp"].iloc[i]).year}
                for h in (3, 5, 10, 20):
                    r[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                    r[f"g{h}"] = (i % h == 0)
                rows.append(r)
    d = pd.DataFrame(rows)
    drift = {h: np.mean(allret[h]) for h in allret}
    out["drift_by_h"] = pd.Series(drift)
    out["n_regime_days_by_coin_year"] = d.groupby(["coin", "year"]).size()
    # age buckets, per horizon, grid cases
    tbl = []
    for h in (3, 5, 10, 20):
        g = d[d[f"g{h}"] & d[f"f{h}"].notna()].copy()
        g["ex"] = g[f"f{h}"] - drift[h]
        g["ab"] = pd.qcut(g["rawage"].fillna(g["age"]), 3, labels=["young", "mid", "old"], duplicates="drop")
        for k, s in g.groupby("ab"):
            tbl.append({"h": h, "bucket": k, "n": len(s), "mean_ex": s["ex"].mean(),
                        "t": s["ex"].mean() / (s["ex"].std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
        for var in ["rawage", "depth", "since", "ret5"]:
            gg = g[[var, "ex"]].dropna()
            if len(gg) > 5:
                sl = stats.linregress(gg[var], gg["ex"])
                tbl.append({"h": h, "bucket": "slope_" + var, "n": len(gg), "mean_ex": sl.slope, "t": sl.slope / sl.stderr})
        tbl.append({"h": h, "bucket": "all", "n": len(g), "mean_ex": g["ex"].mean(),
                    "t": g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g)))})
    out["by_horizon"] = pd.DataFrame(tbl)
    g = d[d["g10"] & d["f10"].notna()].copy()
    g["ex"] = g["f10"] - drift[10]
    out["10d_by_coin_year"] = g.groupby(["coin", "year"])["ex"].agg(["count", "mean"])
    g["db"] = pd.qcut(g["depth"], 3, labels=["shallow", "mid", "deep"], duplicates="drop")
    out["10d_by_depth"] = g.groupby("db")["ex"].agg(["count", "mean", "std"])
    g["sb"] = pd.qcut(g["since"], 3, duplicates="drop")
    out["10d_by_since_low"] = g.groupby("sb")["ex"].agg(["count", "mean", "std"])
    out["rawage_vs_age_corr"] = float(d[["rawage", "age"]].corr().iloc[0, 1])
    out["age_desc"] = d["rawage"].describe()
    return out
