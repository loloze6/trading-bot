def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(c)
            # age of trend state and previous state
            age = np.zeros(n); prev = np.array(["none"]*n, dtype=object)
            last_state = None; start = 0; before = "none"
            for i in range(n):
                if tr[i] != last_state:
                    before = last_state if last_state is not None else "none"
                    last_state = tr[i]; start = i
                age[i] = i - start; prev[i] = before
            for i in range(0, n, 10):
                r = {"coin": coin, "w": w, "i": i, "trend": tr[i], "ag": ag[i], "age": age[i], "prev": prev[i],
                     "ts": df["timestamp"].iloc[i]}
                r["past20"] = c[i]/c[i-20]-1 if i >= 20 else np.nan
                r["past5"] = c[i]/c[i-5]-1 if i >= 5 else np.nan
                for h in (3, 5, 10, 20):
                    r[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    for h in (3, 5, 10, 20):
        d[f"x{h}"] = d[f"f{h}"] - d.groupby("coin")[f"f{h}"].transform("mean")
    out = {}
    def reg(g, x, y):
        g = g[[x, y]].dropna()
        if len(g) < 10: return (len(g), np.nan, np.nan)
        s = stats.linregress(g[x], g[y]); return (len(g), s.slope, s.slope/s.stderr)
    res = []
    for tr_ in ["choppy", "falling", "rising"]:
        for side in ["fall", "rise", "all"]:
            g = d[d.trend == tr_].copy()
            if side == "fall": g = g[g.past20 < 0]
            if side == "rise": g = g[g.past20 > 0]
            for h in (3, 5, 10, 20):
                n_, s_, t_ = reg(g, "past20", f"x{h}")
                res.append({"trend": tr_, "side": side, "h": h, "n": n_, "slope": s_, "t": t_,
                            "mean_x": g[f"x{h}"].mean(), "mean_f": g[f"f{h}"].mean()})
    out["slope past20 -> excess fwd"] = pd.DataFrame(res)
    # choppy falls: by agitation and by previous state
    g = d[(d.trend == "choppy") & (d.past20 < 0)]
    res = []
    for key in ["ag", "prev"]:
        for k, gg in g.groupby(key):
            n_, s_, t_ = reg(gg, "past20", "x10")
            res.append({"by": key, "k": k, "n": n_, "slope": s_, "t": t_, "mean_x10": gg.x10.mean(),
                        "t_mean": gg.x10.mean()/(gg.x10.std()/np.sqrt(len(gg.x10.dropna())))})
    out["choppy falls by agitation/prev"] = pd.DataFrame(res)
    # falling state age (the brief's own situation)
    f = d[d.trend == "falling"].copy()
    f["agebin"] = pd.cut(f.age, [-1, 20, 40, 60, 100, 1000])
    out["falling by age"] = f.groupby("agebin").agg(n=("x10", "count"), f10=("f10", "mean"), x10=("x10", "mean"),
                                                    x20=("x20", "mean"), sd=("x10", "std"))
    f2 = f[["age", "x10"]].dropna()
    s = stats.linregress(f2.age, f2.x10); out["falling: x10 on age slope,t,n"] = f"{s.slope:.6f}, {s.slope/s.stderr:.2f}, {len(f2)}"
    # choppy fall terciles by year
    g = g.copy(); g["yr"] = pd.to_datetime(g.ts).dt.year
    g["terc"] = pd.qcut(g.past20, 3, labels=["deep", "mid", "shallow"])
    out["choppy falls tercile"] = g.groupby("terc").agg(n=("x10", "count"), x10=("x10", "mean"), x5=("x5", "mean"), x20=("x20", "mean"))
    out["choppy falls by year"] = g.groupby("yr").agg(n=("x10", "count"), x10=("x10", "mean"), f10=("f10", "mean"))
    out["choppy falls by coin"] = g.groupby("coin").agg(n=("x10", "count"), x10=("x10", "mean"))
    return out
