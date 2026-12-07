def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        allr = {h: [] for h in (5, 10, 20)}
        for w, b in ws.items():
            c = b["close"].values
            for h in allr:
                for i in range(0, len(c) - h, h):
                    allr[h].append(c[i+h]/c[i]-1)
        drift[coin] = {h: (np.mean(v) if len(v) else np.nan) for h, v in allr.items()}
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            inreg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            age = np.zeros(len(b)); run = 0
            for i in range(len(b)):
                run = run + 1 if inreg[i] else 0
                age[i] = run
            c = b["close"].values; lo = b["low"].values; n = len(b)
            fc = b["forecast"].values if "forecast" in b.columns else np.full(n, np.nan)
            for i in range(0, n, 10):
                if not inreg[i]: continue
                r = {"coin": coin, "w": w, "age": age[i], "fc": fc[i], "first_bar_inreg": bool(inreg[0])}
                for h in (5, 10, 20):
                    if i + h < n:
                        r[f"x{h}"] = c[i+h]/c[i]-1 - drift[coin][h]
                        r[f"t{h}"] = c[i+h]/c[i]-1
                r["dd60"] = c[i]/c[max(0, i-60):i+1].max()-1
                r["ret20"] = c[i]/c[max(0, i-20)]-1
                j = int(np.argmin(lo[max(0, i-60):i+1])); r["since_low"] = min(i, 60) - j
                rows.append(r)
    df = pd.DataFrame(rows)
    out["n_total"] = len(df)
    out["n_by_coin"] = df.groupby("coin").agg(n=("x10", "count"), x5=("x5", "mean"), x10=("x10", "mean"), x20=("x20", "mean"), t10=("t10","mean"), age=("age","mean"))
    df["ageb"] = pd.qcut(df["age"].rank(method="first"), 4, labels=["q1young", "q2", "q3", "q4old"])
    out["by_age_q"] = df.groupby("ageb").agg(n=("x10", "count"), age_min=("age","min"), age_max=("age","max"), fc=("fc","mean"), x5=("x5", "mean"), x10=("x10", "mean"), x20=("x20", "mean"), t10=("t10","mean"))
    res = {}
    for xv in ("fc", "age", "dd60", "ret20", "since_low"):
        for h in ("x5", "x10", "x20"):
            s = df[[xv, h]].dropna()
            if len(s) > 10 and s[xv].std() > 0:
                lr = stats.linregress(s[xv], s[h])
                res[f"{h}~{xv}"] = {"slope": lr.slope, "t": lr.slope/lr.stderr, "n": len(s), "spearman": stats.spearmanr(s[xv], s[h])[0]}
    out["slopes"] = pd.DataFrame(res).T
    # multivariate: x10 on age, dd60, since_low
    s = df[["x10", "age", "dd60", "since_low"]].dropna()
    X = np.column_stack([np.ones(len(s)), s["age"], s["dd60"], s["since_low"]])
    y = s["x10"].values
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    sig2 = resid @ resid / (len(y) - X.shape[1])
    se = np.sqrt(np.diag(sig2 * np.linalg.inv(X.T @ X)))
    out["multi_x10"] = pd.DataFrame({"beta": beta, "t": beta/se}, index=["const", "age", "dd60", "since_low"])
    out["by_window"] = df.groupby("w").agg(n=("x10", "count"), x10=("x10", "mean"), age=("age", "mean"))
    df["ddb"] = pd.qcut(df["dd60"].rank(method="first"), 3, labels=["deep", "mid", "shallow"])
    out["age_x_depth"] = df.pivot_table(index="ageb", columns="ddb", values="x10", aggfunc="mean", observed=False)
    out["age_x_depth_n"] = df.pivot_table(index="ageb", columns="ddb", values="x10", aggfunc="count", observed=False)
    df["slb"] = pd.qcut(df["since_low"].rank(method="first"), 3, labels=["near_low", "mid", "far_from_low"])
    out["by_since_low"] = df.groupby("slb", observed=False).agg(n=("x10","count"), x10=("x10","mean"), x20=("x20","mean"))
    df["r20b"] = pd.qcut(df["ret20"].rank(method="first"), 3, labels=["fell_most", "mid", "rose"])
    out["by_ret20"] = df.groupby("r20b", observed=False).agg(n=("x10","count"), x10=("x10","mean"), x20=("x20","mean"))
    out["share_window_starts_in_regime"] = df["first_bar_inreg"].mean()
    out["by_year_t"] = df.assign(yr=df["w"]).groupby("first_bar_inreg").agg(n=("x10","count"), x10=("x10","mean"))
    return out
