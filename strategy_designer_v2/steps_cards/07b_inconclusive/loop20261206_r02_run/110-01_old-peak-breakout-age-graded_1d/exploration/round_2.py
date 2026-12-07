def explore(data):
    import numpy as np, pandas as pd, json, ast
    from scipy import stats
    bars = data["bars"]
    out = {}
    def age_of(v):
        if isinstance(v, dict):
            dd = v
        else:
            try:
                dd = json.loads(v)
            except Exception:
                try:
                    dd = ast.literal_eval(v)
                except Exception:
                    return np.nan
        try:
            return float(dd["peak_age"]["last_history_value"])
        except Exception:
            return np.nan
    base = {}
    rows = []
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            c = df["close"].values
            for i in range(0, len(c) - 20, 20):
                allr.append(c[i + 20] / c[i] - 1)
        base[coin] = np.mean(allr) if allr else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            c = df["close"].values
            n = len(c)
            clr = (df["regime"] == "trending").values
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            if "debug_info.components" in df.columns:
                ages = df["debug_info.components"].apply(age_of).values
            else:
                ages = np.full(n, np.nan)
            seen = set()
            for i in range(n):
                if not (clr[i] and rc[i]) or i + 20 >= n:
                    continue
                cell = i // 20
                if cell in seen:
                    continue
                seen.add(cell)
                rows.append({"coin": coin, "win": w, "age": ages[i],
                             "x20": c[i + 20] / c[i] - 1 - base[coin],
                             "x10": (c[i + 10] / c[i] - 1) if i + 10 < n else np.nan,
                             "ts": pd.Timestamp(df["timestamp"].iloc[i])})
    d = pd.DataFrame(rows)
    out["n cases, n with age"] = f"{len(d)}, {int(d['age'].notna().sum())}"
    a = d.dropna(subset=["age"])
    if len(a) > 4:
        out["spearman age vs x20"] = f"rho {stats.spearmanr(a['age'], a['x20']).correlation:.3f}, n {len(a)}"
        a = a.copy()
        a["ageq"] = pd.qcut(a["age"].rank(method="first"), 3, labels=["young", "mid", "old"])
        out["by age tercile"] = a.groupby("ageq").agg(mean_x20=("x20", "mean"), median_x20=("x20", "median"),
                                                      share_pos=("x20", lambda s: (s > 0).mean()),
                                                      mean_age=("age", "mean"), n=("x20", "count"))
        a["agebin"] = pd.cut(a["age"], [0, 5, 30, 120, 366])
        out["by age bin"] = a.groupby("agebin", observed=True)["x20"].agg(["mean", "median", "count"])
    out["by window x20"] = d.groupby("win")["x20"].agg(["mean", "count"])
    out["share x20>0 all"] = float((d["x20"] > 0).mean())
    out["sd x20"] = float(d["x20"].std())
    return out
