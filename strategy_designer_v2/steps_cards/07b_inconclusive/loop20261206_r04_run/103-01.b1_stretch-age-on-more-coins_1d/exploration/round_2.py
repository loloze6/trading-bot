def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    hold = {}
    colinfo = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in (3, 5, 10, 20)}
        for w, b in wins.items():
            c = b["close"].values
            for h in allr:
                for i in range(0, len(c) - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        hold[coin] = {h: np.mean(v) for h, v in allr.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            cols = [k for k in b.columns if "stretch_age" in k and "last_history" in k]
            colinfo[coin] = cols[0] if cols else "none"
            c = b["close"].values
            n = len(c)
            inr = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            run = np.zeros(n); r = 0
            for i in range(n):
                r = r + 1 if inr[i] else 0
                run[i] = r
            raw = pd.to_numeric(b[cols[0]], errors="coerce").values if cols else np.full(n, np.nan)
            hi60 = pd.Series(c).rolling(60, min_periods=20).max().values
            for i in range(0, n, 5):
                if not inr[i] or not (b["forecast"].iloc[i] > 0):
                    continue
                rec = {"coin": coin, "w": w, "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                       "age": raw[i] if not np.isnan(raw[i]) else run[i],
                       "agesrc": 1 if not np.isnan(raw[i]) else 0,
                       "fc": b["forecast"].iloc[i],
                       "dd60": c[i] / hi60[i] - 1 if not np.isnan(hi60[i]) else np.nan,
                       "past20": c[i] / c[i - 20] - 1 if i >= 20 else np.nan}
                for h in (3, 5, 10, 20):
                    rec[f"x{h}"] = (c[i + h] / c[i] - 1 - hold[coin][h]) if i + h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    out["age column per coin"] = pd.Series(colinfo)
    out["n cases; share age from record"] = pd.Series({"n": len(df), "share_rec": df["agesrc"].mean()})
    med = df["age"].median()
    out["median age"] = float(med)
    df["q"] = pd.qcut(df["age"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["by age quartile"] = df.groupby("q")[["age", "x3", "x5", "x10", "x20"]].mean().round(4).assign(
        n=df.groupby("q").size())
    def welch(col, sub, key="age", m=None):
        m = sub[key].median() if m is None else m
        o = sub.loc[sub[key] > m, col].dropna(); y = sub.loc[sub[key] <= m, col].dropna()
        if len(o) < 3 or len(y) < 3: return np.nan
        return stats.ttest_ind(o, y, equal_var=False).statistic
    out["older-younger t by horizon"] = pd.Series({h: welch(f"x{h}", df, m=med) for h in ("3", "5", "10", "20")}).round(2)
    g = []
    for k, sub in df.groupby("coin"):
        g.append({"coin": k, "n": len(sub), "mean_x5": sub["x5"].mean(),
                  "old_x5": sub.loc[sub["age"] > med, "x5"].mean(), "young_x5": sub.loc[sub["age"] <= med, "x5"].mean(),
                  "n_old": int((sub["age"] > med).sum()), "t": welch("x5", sub, m=med)})
    out["by coin"] = pd.DataFrame(g).round(4)
    g = []
    for k, sub in df.groupby("year"):
        g.append({"year": k, "n": len(sub), "old_x5": sub.loc[sub["age"] > med, "x5"].mean(),
                  "young_x5": sub.loc[sub["age"] <= med, "x5"].mean(), "n_old": int((sub["age"] > med).sum()),
                  "old_x10": sub.loc[sub["age"] > med, "x10"].mean(), "young_x10": sub.loc[sub["age"] <= med, "x10"].mean()})
    out["by year"] = pd.DataFrame(g).round(4)
    out["spearman"] = pd.Series({
        "age_x5": stats.spearmanr(df["age"], df["x5"], nan_policy="omit")[0],
        "age_x10": stats.spearmanr(df["age"], df["x10"], nan_policy="omit")[0],
        "age_x20": stats.spearmanr(df["age"], df["x20"], nan_policy="omit")[0],
        "dd60_x5": stats.spearmanr(df["dd60"], df["x5"], nan_policy="omit")[0],
        "past20_x5": stats.spearmanr(df["past20"], df["x5"], nan_policy="omit")[0],
        "age_dd60": stats.spearmanr(df["age"], df["dd60"], nan_policy="omit")[0]}).round(3)
    # age effect within depth halves
    dm = df["dd60"].median()
    g = []
    for lab, sub in (("deep", df[df["dd60"] <= dm]), ("shallow", df[df["dd60"] > dm])):
        g.append({"depth": lab, "n": len(sub), "old_x5": sub.loc[sub["age"] > med, "x5"].mean(),
                  "young_x5": sub.loc[sub["age"] <= med, "x5"].mean(), "t": welch("x5", sub, m=med)})
    out["age within depth halves"] = pd.DataFrame(g).round(4)
    # one-sample t of old-half x5 and x10 by day (cases same day few here)
    o = df[df["age"] > med]
    out["older half mean, t"] = pd.Series({
        "x5_mean": o["x5"].mean(), "x5_t": stats.ttest_1samp(o["x5"].dropna(), 0).statistic,
        "x10_mean": o["x10"].mean(), "x10_t": stats.ttest_1samp(o["x10"].dropna(), 0).statistic,
        "n": len(o)}).round(4)
    return out
