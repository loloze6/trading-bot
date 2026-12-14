def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(df)
            fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            age = df.get("debug_info.components.stretch_age.last_history_value")
            age = age.values if age is not None else np.full(n, np.nan)
            # run of falling agitated days inside window
            run = np.zeros(n); r = 0
            for i in range(n):
                r = r + 1 if fa[i] else 0
                run[i] = r
            for i in range(n):
                d = {"coin": coin, "w": w, "i": i, "fa": fa[i], "age": age[i], "run": run[i],
                     "year": pd.Timestamp(df["timestamp"].iloc[i]).year,
                     "ret20b": c[i] / c[i-20] - 1 if i >= 20 else np.nan,
                     "ret5b": c[i] / c[i-5] - 1 if i >= 5 else np.nan,
                     "dd": c[i] / c[:i+1].max() - 1}
                for h in (3, 5, 10, 20):
                    d[f"f{h}"] = c[i+h] / c[i] - 1 if i + h < n else np.nan
                    d[f"g{h}"] = (i % h == 0)
                rows.append(d)
    X = pd.DataFrame(rows)
    out = {}
    drift = {h: X[X[f"g{h}"]].groupby("coin")[f"f{h}"].mean() for h in (3, 5, 10, 20)}
    out["drift by coin h"] = pd.DataFrame(drift)
    fa = X[X.fa].copy()
    out["fa coin-days by coin"] = fa.groupby("coin").size()
    out["fa age describe"] = fa["age"].describe()
    for h in (3, 5, 10, 20):
        fa[f"x{h}"] = fa[f"f{h}"] - fa["coin"].map(drift[h])
    fa["agebin"] = pd.cut(fa["age"], [-1e9, 0, 20, 50, 100, 1e9], labels=["<=0", "1-20", "21-50", "51-100", ">100"])
    res = []
    for h in (3, 5, 10, 20):
        g = fa[fa[f"g{h}"]].dropna(subset=[f"x{h}"])
        for b, gg in g.groupby("agebin", observed=True):
            x = gg[f"x{h}"]
            res.append({"h": h, "bin": b, "n": len(x), "mean": x.mean(),
                        "t": x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan})
        gg = g.dropna(subset=["age"])
        if len(gg) > 5:
            s = stats.linregress(gg["age"], gg[f"x{h}"])
            res.append({"h": h, "bin": "slope_age", "n": len(gg), "mean": s.slope, "t": s.slope / s.stderr})
            s = stats.linregress(gg["dd"], gg[f"x{h}"])
            res.append({"h": h, "bin": "slope_dd", "n": len(gg), "mean": s.slope, "t": s.slope / s.stderr})
            s2 = gg.dropna(subset=["ret20b"])
            s = stats.linregress(s2["ret20b"], s2[f"x{h}"])
            res.append({"h": h, "bin": "slope_ret20", "n": len(s2), "mean": s.slope, "t": s.slope / s.stderr})
            s2 = gg.dropna(subset=["ret5b"])
            s = stats.linregress(s2["ret5b"], s2[f"x{h}"])
            res.append({"h": h, "bin": "slope_ret5", "n": len(s2), "mean": s.slope, "t": s.slope / s.stderr})
    out["fa excess by age bin and h (grid)"] = pd.DataFrame(res)
    g = fa[fa["g10"]].dropna(subset=["x10"])
    out["fa 10d excess by coin"] = g.groupby("coin")["x10"].agg(["count", "mean"])
    out["fa 10d excess by year"] = g.groupby("year")["x10"].agg(["count", "mean"])
    out["fa 10d excess by window"] = g.groupby("w")["x10"].agg(["count", "mean"])
    # ret20 quintiles h=10
    g2 = g.dropna(subset=["ret20b"]).copy()
    g2["q"] = pd.qcut(g2["ret20b"], 4, labels=False)
    out["fa 10d excess by past20 return quartile"] = g2.groupby("q").agg(n=("x10", "size"), past=("ret20b", "mean"), x=("x10", "mean"))
    g3 = fa[fa["g5"]].dropna(subset=["x5", "ret5b"]).copy()
    g3["q"] = pd.qcut(g3["ret5b"], 4, labels=False)
    out["fa 5d excess by past5 return quartile"] = g3.groupby("q").agg(n=("x5", "size"), past=("ret5b", "mean"), x=("x5", "mean"))
    return out
