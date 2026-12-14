def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            hi = b["high"].values.astype(float); lo = b["low"].values.astype(float)
            n = len(c)
            for i in range(n):
                rec = {"coin": coin, "win": w, "pos": i,
                       "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                       "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                       "fc": b["forecast"].iloc[i]}
                for k in (3, 5, 10, 20):
                    rec[f"p{k}"] = c[i]/c[i-k]-1 if i >= k else np.nan
                if i >= 20:
                    rec["dd20"] = c[i]/hi[i-19:i+1].max()-1
                    rec["up20"] = c[i]/lo[i-19:i+1].min()-1
                else:
                    rec["dd20"] = np.nan; rec["up20"] = np.nan
                for h in (1, 3, 7):
                    rec[f"r{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    for h in (1, 3, 7):
        g = df[(df.pos % h == 0)]
        d = g.groupby("coin")[f"r{h}"].mean()
        df[f"x{h}"] = df[f"r{h}"] - df["coin"].map(d)
    fa = df[(df.trend == "falling") & (df.agit == "agitated")]
    out = {}
    res = []
    for h in (1, 3, 7):
        g = fa[(fa.pos % h == 0)]
        for s in ("p3", "p5", "p10", "p20", "dd20", "up20"):
            gg = g.dropna(subset=[s, f"x{h}"])
            if len(gg) < 8: continue
            sl = stats.linregress(gg[s], gg[f"x{h}"])
            res.append({"h": h, "sig": s, "n": len(gg), "slope": sl.slope, "t": sl.slope/sl.stderr})
    out["slopes fwd excess on past measures"] = pd.DataFrame(res)
    g3 = fa[(fa.pos % 3 == 0)].dropna(subset=["x3", "p5", "up20"]).copy()
    g3["q5"] = pd.qcut(g3["p5"], 4, labels=False)
    out["3d excess by p5 quartile"] = g3.groupby("q5").agg(n=("x3", "size"), p5=("p5", "mean"), x3=("x3", "mean"), up=("r3", lambda s: (s > 0).mean()))
    g3["qu"] = pd.qcut(g3["up20"], 4, labels=False)
    out["3d excess by up20 quartile (rise off 20d low)"] = g3.groupby("qu").agg(n=("x3", "size"), up20=("up20", "mean"), x3=("x3", "mean"))
    g1 = fa[(fa.pos % 1 == 0)].dropna(subset=["x1", "p5"]).copy()
    g1["q5"] = pd.qcut(g1["p5"], 4, labels=False)
    out["1d excess by p5 quartile"] = g1.groupby("q5").agg(n=("x1", "size"), p5=("p5", "mean"), x1=("x1", "mean"))
    g3["fneg"] = g3["fc"] < 0
    out["3d excess by forecast<0"] = g3.groupby("fneg").agg(n=("x3", "size"), x3=("x3", "mean"))
    out["3d p5-low quartile by coin"] = g3[g3.q5 == 0].groupby("coin").agg(n=("x3", "size"), x3=("x3", "mean"))
    out["3d p5-low quartile by year"] = g3[g3.q5 == 0].groupby("year").agg(n=("x3", "size"), x3=("x3", "mean"))
    return out
