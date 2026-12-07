def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    rows = []
    hold = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in (3, 5, 10, 20)}
        for w, b in wins.items():
            c = b["close"].values
            n = len(c)
            for h in allr:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        hold[coin] = {h: np.mean(v) for h, v in allr.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            inr = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            # run length inside window
            run = np.zeros(n); r = 0
            for i in range(n):
                r = r + 1 if inr[i] else 0
                run[i] = r
            raw = []
            for x in b["debug_info.components"]:
                v = np.nan
                try:
                    d = x if isinstance(x, dict) else (json.loads(x) if isinstance(x, str) else None)
                except Exception:
                    try:
                        d = ast.literal_eval(x)
                    except Exception:
                        d = None
                if isinstance(d, dict) and "stretch_age" in d:
                    try:
                        v = float(d["stretch_age"].get("last_history_value"))
                    except Exception:
                        pass
                raw.append(v)
            raw = np.array(raw)
            for i in range(0, n, 5):
                if not inr[i] or not (b["forecast"].iloc[i] > 0):
                    continue
                rec = {"coin": coin, "w": w, "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                       "age": raw[i], "run": run[i]}
                for h in (3, 5, 10, 20):
                    rec[f"x{h}"] = (c[i + h] / c[i] - 1 - hold[coin][h]) if i + h < n else np.nan
                # past 20-day return (depth proxy)
                rec["past20"] = c[i] / c[i - 20] - 1 if i >= 20 else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    out = {}
    out["n cases, age non-missing"] = pd.Series({"n": len(df), "age_ok": int(df["age"].notna().sum())})
    a = df["age"].fillna(df["run"])
    df["a"] = a
    df["q"] = pd.qcut(df["a"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["by age quartile"] = df.groupby("q")[["a", "x3", "x5", "x10", "x20"]].agg(["mean", "count"]).round(4)
    med = df["a"].median()
    def welch(col, sub):
        o = sub.loc[sub["a"] > med, col].dropna(); y = sub.loc[sub["a"] <= med, col].dropna()
        if len(o) < 3 or len(y) < 3: return np.nan
        return stats.ttest_ind(o, y, equal_var=False).statistic
    out["older-younger t by horizon"] = pd.Series({h: welch(f"x{h}", df) for h in ("3", "5", "10", "20")}).round(2)
    g = []
    for k, sub in df.groupby("coin"):
        g.append({"coin": k, "n": len(sub), "mean_x5": sub["x5"].mean(),
                  "old_x5": sub.loc[sub["a"] > med, "x5"].mean(), "young_x5": sub.loc[sub["a"] <= med, "x5"].mean(),
                  "t": welch("x5", sub), "spearman_age_x5": stats.spearmanr(sub["a"], sub["x5"], nan_policy="omit")[0]})
    out["by coin"] = pd.DataFrame(g).round(4)
    g = []
    for k, sub in df.groupby("year"):
        g.append({"year": k, "n": len(sub), "old_x5": sub.loc[sub["a"] > med, "x5"].mean(),
                  "young_x5": sub.loc[sub["a"] <= med, "x5"].mean(), "n_old": int((sub["a"] > med).sum())})
    out["by year"] = pd.DataFrame(g).round(4)
    out["spearman age vs x5, x10; past20 vs x5"] = pd.Series({
        "age_x5": stats.spearmanr(df["a"], df["x5"], nan_policy="omit")[0],
        "age_x10": stats.spearmanr(df["a"], df["x10"], nan_policy="omit")[0],
        "past20_x5": stats.spearmanr(df["past20"], df["x5"], nan_policy="omit")[0],
        "age_past20": stats.spearmanr(df["a"], df["past20"], nan_policy="omit")[0]}).round(3)
    out["median age"] = float(med)
    return out
