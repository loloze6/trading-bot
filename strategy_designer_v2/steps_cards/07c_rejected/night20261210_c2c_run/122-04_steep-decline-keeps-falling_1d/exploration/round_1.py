def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            n = len(c)
            for h in (1, 3, 7, 14):
                pass
            for i in range(n):
                rec = {"coin": coin, "win": w, "pos": i,
                       "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                       "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                       "fc": b["forecast"].iloc[i]}
                rec["p20"] = c[i]/c[i-20]-1 if i >= 20 else np.nan
                rec["p5"] = c[i]/c[i-5]-1 if i >= 5 else np.nan
                rec["p1"] = c[i]/c[i-1]-1 if i >= 1 else np.nan
                for h in (1, 3, 7, 14):
                    rec[f"r{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    out = {}
    # drift per coin and horizon, on each horizon's grid over all windows
    for h in (1, 3, 7, 14):
        g = df[(df.pos % h == 0)]
        d = g.groupby("coin")[f"r{h}"].mean()
        df[f"d{h}"] = df["coin"].map(d)
        df[f"x{h}"] = df[f"r{h}"] - df[f"d{h}"]
    fa = df[(df.trend == "falling") & (df.agit == "agitated")]
    # by horizon: mean excess, t, n on grid
    res = []
    for h in (1, 3, 7, 14):
        g = fa[(fa.pos % h == 0)].dropna(subset=[f"x{h}"])
        x = g[f"x{h}"]
        res.append({"h": h, "n": len(x), "mean_excess": x.mean(), "t": x.mean()/(x.std()/np.sqrt(len(x))),
                    "mean_raw": g[f"r{h}"].mean(), "share_up": (g[f"r{h}"] > 0).mean()})
    out["FA excess by horizon (grid)"] = pd.DataFrame(res)
    # 7-day grid by quintile of 20-day return
    g7 = fa[(fa.pos % 7 == 0)].dropna(subset=["x7", "p20"]).copy()
    g7["q20"] = pd.qcut(g7["p20"], 5, labels=False)
    out["7d excess by p20 quintile"] = g7.groupby("q20").agg(n=("x7", "size"), p20=("p20", "mean"),
                                                            x7=("x7", "mean"), r7=("r7", "mean"), up=("r7", lambda s: (s > 0).mean()))
    g14 = fa[(fa.pos % 14 == 0)].dropna(subset=["x14", "p20"]).copy()
    g14["q20"] = pd.qcut(g14["p20"], 4, labels=False)
    out["14d excess by p20 quartile"] = g14.groupby("q20").agg(n=("x14", "size"), p20=("p20", "mean"), x14=("x14", "mean"))
    g7["q5"] = pd.qcut(g7["p5"], 4, labels=False)
    out["7d excess by p5 quartile"] = g7.groupby("q5").agg(n=("x7", "size"), p5=("p5", "mean"), x7=("x7", "mean"))
    g7["q1"] = pd.qcut(g7["p1"], 4, labels=False)
    out["7d excess by p1 quartile"] = g7.groupby("q1").agg(n=("x7", "size"), p1=("p1", "mean"), x7=("x7", "mean"))
    out["7d excess by coin"] = g7.groupby("coin").agg(n=("x7", "size"), x7=("x7", "mean"), r7=("r7", "mean"))
    out["7d excess by year"] = g7.groupby("year").agg(n=("x7", "size"), x7=("x7", "mean"), r7=("r7", "mean"))
    # 1d grid: day after vs days 2-7 (r7 - r1 approx)
    g7["r2to7"] = (1+g7["r7"])/(1+g7["r1"]) - 1
    out["day1 vs days2-7 (7d grid)"] = pd.Series({"r1_mean": g7["r1"].mean(), "r2to7_mean": g7["r2to7"].mean(),
        "t_r1": stats.ttest_1samp(g7["r1"].dropna(), 0).statistic, "t_r2to7": stats.ttest_1samp(g7["r2to7"].dropna(), 0).statistic})
    # correlations p20 vs forward excess at each horizon
    cc = []
    for h in (1, 3, 7, 14):
        g = fa[(fa.pos % h == 0)].dropna(subset=[f"x{h}", "p20", "p5"])
        cc.append({"h": h, "n": len(g), "corr_p20": g["p20"].corr(g[f"x{h}"]), "corr_p5": g["p5"].corr(g[f"x{h}"])})
    out["corr past return vs fwd excess"] = pd.DataFrame(cc)
    return out
