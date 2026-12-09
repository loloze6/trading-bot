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
            age = np.zeros(n); prev = np.array(["none"]*n, dtype=object)
            last_state = None; start = 0; before = "none"
            for i in range(n):
                if tr[i] != last_state:
                    before = last_state if last_state is not None else "none"
                    last_state = tr[i]; start = i
                age[i] = i - start; prev[i] = before
            for i in range(0, n, 10):
                r = {"coin": coin, "w": w, "trend": tr[i], "ag": ag[i], "age": age[i], "prev": prev[i],
                     "day": str(pd.to_datetime(df["timestamp"].iloc[i]).date()),
                     "yr": pd.to_datetime(df["timestamp"].iloc[i]).year}
                r["past20"] = c[i]/c[i-20]-1 if i >= 20 else np.nan
                for h in (5, 10, 20):
                    r[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    for h in (5, 10, 20):
        d[f"x{h}"] = d[f"f{h}"] - d.groupby("coin")[f"f{h}"].transform("mean")
    def creg(g, x, y):
        g = g[[x, y, "day"]].dropna()
        if len(g) < 15: return {"n": len(g), "days": g.day.nunique(), "slope": np.nan, "t_cl": np.nan}
        X = g[x].values - g[x].mean(); Y = g[y].values - g[y].mean()
        b = (X*Y).sum()/(X*X).sum(); e = Y - b*X
        sc = pd.Series(X*e).groupby(g.day.values).sum()
        se = np.sqrt((sc**2).sum())/(X*X).sum()
        return {"n": len(g), "days": g.day.nunique(), "slope": b, "t_cl": b/se}
    out = {}
    # 1. falling: excess fwd on age of falling state
    res = []
    f = d[d.trend == "falling"]
    for sub, gg in [("all", f), ("prev choppy", f[f.prev == "choppy"]), ("agitated", f[f.ag == "agitated"]),
                    ("calm", f[f.ag == "calm"]), ("past20<0", f[f.past20 < 0])]:
        for h in (5, 10, 20):
            r = creg(gg, "age", f"x{h}"); r.update({"sub": sub, "h": h}); res.append(r)
    out["falling: x on age (clustered)"] = pd.DataFrame(res)
    fa = f.copy(); fa["half"] = np.where(fa.yr <= 2019, "<=2019", ">=2020")
    fa["young"] = np.where(fa.age <= 40, "age<=40", "age>40")
    out["falling young/old by half"] = fa.groupby(["half", "young"]).agg(n=("x10", "count"), x10=("x10", "mean"), x20=("x20", "mean"))
    # 2. choppy: momentum both sides, clustered
    res = []
    ch = d[d.trend == "choppy"]
    for sub, gg in [("all", ch), ("calm", ch[ch.ag == "calm"]), ("agitated", ch[ch.ag == "agitated"]),
                    ("prev rising", ch[ch.prev == "rising"]), ("prev falling", ch[ch.prev == "falling"]),
                    ("<=2019", ch[ch.yr <= 2019]), (">=2020", ch[ch.yr >= 2020])]:
        for h in (5, 10):
            r = creg(gg, "past20", f"x{h}"); r.update({"sub": sub, "h": h}); res.append(r)
    out["choppy: x on past20 both sides"] = pd.DataFrame(res)
    # 3. choppy after rising: graded by youth of choppy state (fewer days since leaving rising -> deeper fall?)
    cr = ch[ch.prev == "rising"]
    res = []
    for h in (5, 10, 20):
        r = creg(cr, "age", f"x{h}"); r.update({"h": h}); res.append(r)
    out["choppy after rising: x on age"] = pd.DataFrame(res)
    cr2 = cr.copy(); cr2["ab"] = pd.cut(cr2.age, [-1, 10, 20, 40, 1000])
    out["choppy after rising by age"] = cr2.groupby("ab").agg(n=("x10", "count"), x10=("x10", "mean"), x20=("x20", "mean"), past20=("past20", "mean"))
    return out
