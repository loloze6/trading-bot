def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            inreg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            age = np.zeros(n, dtype=int)
            for i in range(n):
                age[i] = (age[i-1] + 1) if (inreg[i] and i > 0) else (1 if inreg[i] else 0)
            peak = pd.Series(c).cummax().values
            for i in range(n):
                r = {"coin": coin, "w": w, "i": i, "inreg": inreg[i], "age": age[i],
                     "dd": c[i]/peak[i]-1,
                     "r5b": c[i]/c[i-5]-1 if i >= 5 else np.nan,
                     "r20b": c[i]/c[i-20]-1 if i >= 20 else np.nan,
                     "ts": b["timestamp"].iloc[i]}
                for h in (1, 3, 5, 10, 20):
                    r[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(r)
    df = pd.DataFrame(rows)
    out = {}
    # drift per coin on each horizon grid
    drift = {}
    for h in (1, 3, 5, 10, 20):
        g = df[df["i"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(drift[h])
    reg = df[df["inreg"]].copy()
    reg["day"] = pd.to_datetime(reg["ts"]).dt.floor("D")
    reg["year"] = pd.to_datetime(reg["ts"]).dt.year
    res = []
    for h in (1, 3, 5, 10, 20):
        g = reg[(reg["i"] % h == 0)].dropna(subset=[f"x{h}"])
        x = g[f"x{h}"]
        sl = stats.linregress(g["age"], x)
        res.append({"h": h, "n": len(g), "mean_excess": x.mean(), "t_mean": x.mean()/(x.std()/np.sqrt(len(x))),
                    "mean_total": g[f"f{h}"].mean(), "corr_age": sl.rvalue, "t_slope_age": sl.slope/sl.stderr,
                    "corr_dd": np.corrcoef(g["dd"], x)[0,1],
                    "corr_r20b": g[["r20b"]].assign(x=x).dropna().corr().iloc[0,1],
                    "corr_r5b": g[["r5b"]].assign(x=x).dropna().corr().iloc[0,1]})
    out["by_horizon"] = pd.DataFrame(res)
    g5 = reg[reg["i"] % 5 == 0].dropna(subset=["x5"]).copy()
    g5["ageb"] = pd.cut(g5["age"], [0, 10, 20, 40, 60, 100, 1000])
    out["age_bucket_x5"] = g5.groupby("ageb", observed=True)["x5"].agg(["count", "mean", "median", lambda s: (s>0).mean()])
    g5["ddq"] = pd.qcut(g5["dd"], 4, labels=False)
    out["dd_quart_x5"] = g5.groupby("ddq")["x5"].agg(["count", "mean", "median"])
    g5["r5q"] = pd.qcut(g5["r5b"], 4, labels=False)
    out["r5b_quart_x5"] = g5.groupby("r5q")["x5"].agg(["count", "mean", "median"])
    g5["r20q"] = pd.qcut(g5["r20b"], 4, labels=False)
    out["r20b_quart_x5"] = g5.groupby("r20q")["x5"].agg(["count", "mean", "median"])
    out["coin_x5"] = g5.groupby("coin")["x5"].agg(["count", "mean"])
    out["year_x5"] = g5.groupby("year")["x5"].agg(["count", "mean"])
    g10 = reg[reg["i"] % 10 == 0].dropna(subset=["x10"]).copy()
    g10["ageb"] = pd.cut(g10["age"], [0, 20, 40, 80, 1000])
    out["age_bucket_x10"] = g10.groupby("ageb", observed=True)["x10"].agg(["count", "mean"])
    # book daily on regime days
    out["max_age"] = int(reg["age"].max())
    return out
