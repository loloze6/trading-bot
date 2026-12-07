def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats

    def get_age(v):
        if isinstance(v, str):
            try: v = json.loads(v)
            except Exception:
                try: v = ast.literal_eval(v)
                except Exception: return np.nan
        if isinstance(v, dict):
            a = v.get("agitation_age")
            if isinstance(a, dict):
                x = a.get("last_history_value")
                try: return float(x)
                except Exception: return np.nan
        return np.nan

    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            col = "debug_info.components.agitation_age.last_history_value"
            if col in b.columns:
                age = pd.to_numeric(b[col], errors="coerce").values
            else:
                age = b["debug_info.components"].map(get_age).values
            # trend age: consecutive falling days
            fa = (b["regime_trend"] == "falling").astype(int).values
            trun = np.zeros(n)
            for i in range(n):
                trun[i] = trun[i-1] + 1 if (fa[i] and i > 0) else fa[i]
            for h in H:
                for i in range(0, n - h, h):
                    allr[h].append(c[i+h]/c[i]-1)
            # depth: close vs max close of prior 90 bars within window
            roll_max = pd.Series(c).rolling(90, min_periods=20).max().values
            ret20 = pd.Series(c).pct_change(20).values
            for i in range(0, n, 5):
                if b.loc[i, "regime_trend"] == "falling" and b.loc[i, "regime_agitation"] == "agitated":
                    r = {"coin": coin, "win": w, "i": i, "age": age[i], "trend_run": trun[i],
                         "depth": c[i]/roll_max[i]-1 if roll_max[i] == roll_max[i] else np.nan,
                         "ret20": ret20[i], "year": pd.Timestamp(b.loc[i, "timestamp"]).year,
                         "day": str(pd.Timestamp(b.loc[i, "timestamp"]).date())}
                    for h in H:
                        r[f"r{h}"] = c[i+h]/c[i]-1 if i + h < n else np.nan
                    rows.append(r)
        for h in H:
            drift[(coin, h)] = np.mean(allr[h]) if allr[h] else np.nan
            usual[(coin, h)] = np.std(allr[h]) if allr[h] else np.nan
    d = pd.DataFrame(rows)
    for h in H:
        d[f"x{h}"] = d[f"r{h}"] - d["coin"].map(lambda k: drift[(k, h)])

    def slope(df, xcol, ycol):
        df = df[[xcol, ycol, "day"]].dropna()
        if len(df) < 10: return (np.nan, np.nan, len(df))
        x = df[xcol].values; y = df[ycol].values
        X = np.column_stack([np.ones(len(x)), x])
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, g in df.assign(e=e).groupby("day"):
            idx = g.index
            Xi = np.column_stack([np.ones(len(g)), g[xcol].values]); ei = g["e"].values
            s = Xi.T @ ei; meat += np.outer(s, s)
        G = df["day"].nunique()
        V = XtXi @ meat @ XtXi * G/(G-1) * (len(df)-1)/(len(df)-2)
        return (beta[1], beta[1]/np.sqrt(V[1, 1]), len(df))

    out = {}
    out["n cases, age missing"] = pd.Series({"cases": len(d), "age_nan": int(d["age"].isna().sum())})
    hz = {}
    for h in H:
        s, t, n = slope(d.reset_index(drop=True), "age", f"x{h}")
        hz[f"{h}d"] = {"slope_age": s, "t": t, "n": n, "mean_excess": d[f"x{h}"].mean()}
    out["slope on age by horizon"] = pd.DataFrame(hz).T
    oth = {}
    for xc in ["trend_run", "depth", "ret20"]:
        for h in [5, 10, 20]:
            s, t, n = slope(d.reset_index(drop=True), xc, f"x{h}")
            oth[f"{xc}_{h}d"] = {"slope": s, "t": t, "n": n}
    out["slope on other measures"] = pd.DataFrame(oth).T
    d["age_q"] = pd.qcut(d["age"], 4, labels=False, duplicates="drop")
    out["by age quartile"] = d.groupby("age_q").agg(n=("x5", "size"), age_min=("age", "min"), age_max=("age", "max"),
        x5=("x5", "mean"), x10=("x10", "mean"), x20=("x20", "mean"), r5=("r5", "mean"))
    bc = {}
    for k, g in d.groupby("coin"):
        s, t, n = slope(g.reset_index(drop=True), "age", "x5")
        s2, t2, n2 = slope(g.reset_index(drop=True), "age", "x20")
        bc[k] = {"n": n, "t5": t, "t20": t2, "x5": g["x5"].mean()}
    out["by coin"] = pd.DataFrame(bc).T
    by = {}
    for k, g in d.groupby("year"):
        s, t, n = slope(g.reset_index(drop=True), "age", "x5")
        by[k] = {"n": n, "t5": t, "x5": g["x5"].mean(), "age_mean": g["age"].mean()}
    out["by year"] = pd.DataFrame(by).T
    out["corr age vs others"] = d[["age", "trend_run", "depth", "ret20"]].corr()
    return out
