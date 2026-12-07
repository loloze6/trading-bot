def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    out = {}
    rows = []
    drift = {}
    sd = {}
    # parse sample of debug components
    samp = None
    for coin, ws in data["bars"].items():
        allr = {h: [] for h in (5, 10, 20)}
        for w, b in ws.items():
            c = b["close"].values
            for h in allr:
                for i in range(0, len(c) - h, h):
                    allr[h].append(c[i+h]/c[i]-1)
        drift[coin] = {h: np.mean(v) for h, v in allr.items()}
        sd[coin] = {h: np.std(v, ddof=1) for h, v in allr.items()}
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            inreg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            age = np.zeros(len(b)); run = 0
            for i in range(len(b)):
                run = run + 1 if inreg[i] else 0
                age[i] = run
            raw = np.full(len(b), np.nan)
            for i, v in enumerate(b["debug_info.components"].values):
                try:
                    d = v if isinstance(v, dict) else ast.literal_eval(v) if isinstance(v, str) else None
                    if d and "stretch_age" in d:
                        raw[i] = d["stretch_age"].get("last_history_value", np.nan)
                        if samp is None: samp = str(d)[:300]
                except Exception:
                    pass
            c = b["close"].values
            lo = b["low"].values
            n = len(b)
            for i in range(0, n, 10):
                if not inreg[i]: continue
                r = {"coin": coin, "w": w, "age": age[i], "raw": raw[i], "fc": b["forecast"].iloc[i]}
                for h in (5, 10, 20):
                    if i + h < n:
                        r[f"x{h}"] = c[i+h]/c[i]-1 - drift[coin][h]
                # depth: close vs max of last 60 bars in window
                r["dd60"] = c[i]/c[max(0, i-60):i+1].max()-1
                r["ret20"] = c[i]/c[max(0,i-20)]-1
                j = int(np.argmin(lo[max(0, i-60):i+1])); r["since_low"] = min(i, 60) - j
                rows.append(r)
    df = pd.DataFrame(rows)
    out["sample_debug"] = samp
    out["n_by_coin"] = df.groupby("coin").agg(n=("x10", "count"), mean_x10=("x10", "mean"), mean_x20=("x20","mean"), mean_x5=("x5","mean"))
    agevar = "raw" if df["raw"].notna().mean() > 0.5 else "age"
    out["agevar"] = agevar + f" nonnull {df['raw'].notna().mean():.2f}"
    df["ageb"] = pd.qcut(df[agevar].rank(method="first"), 4, labels=["q1young", "q2", "q3", "q4old"])
    out["by_age_q"] = df.groupby("ageb").agg(n=("x10", "count"), age_mean=(agevar, "mean"), x5=("x5", "mean"), x10=("x10", "mean"), x20=("x20", "mean"))
    res = {}
    for xv in ("fc", agevar, "dd60", "ret20", "since_low"):
        for h in ("x5", "x10", "x20"):
            s = df[[xv, h]].dropna()
            if len(s) > 10:
                lr = stats.linregress(s[xv], s[h])
                res[f"{h}~{xv}"] = {"slope": lr.slope, "t": lr.slope/lr.stderr, "n": len(s)}
    out["slopes"] = pd.DataFrame(res).T
    out["by_window"] = df.groupby("w").agg(n=("x10", "count"), x10=("x10", "mean"), age=(agevar, "mean"))
    df["ddb"] = pd.qcut(df["dd60"].rank(method="first"), 3, labels=["deep", "mid", "shallow"])
    out["age_x_depth"] = df.pivot_table(index="ageb", columns="ddb", values="x10", aggfunc="mean")
    out["age_x_depth_n"] = df.pivot_table(index="ageb", columns="ddb", values="x10", aggfunc="count")
    return out
