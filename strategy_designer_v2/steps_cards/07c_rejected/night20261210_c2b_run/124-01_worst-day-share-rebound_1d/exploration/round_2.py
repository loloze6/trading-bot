def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            r1 = np.full(n, np.nan); r1[1:] = c[1:]/c[:-1]-1
            for i in range(20, n):
                d = r1[i-9:i+1]
                d20 = r1[i-19:i+1]
                vol = np.nanstd(d20)
                rec = {"coin": coin, "win": w, "pos": i,
                       "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                       "ret10": c[i]/c[i-10]-1, "worst": np.nanmin(d),
                       "age_worst": 9 - int(np.nanargmin(d)), "vol20": vol}
                for h in (3, 5, 10):
                    rec[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    hold = {}
    for h in (3, 5, 10):
        g = df[df["pos"] % h == 0]
        hold[h] = g.groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(hold[h])
    fa = df[(df.trend == "falling") & (df.agit == "agitated")].copy()
    fa["worst_z"] = fa.worst / fa.vol20
    fa["depth_z"] = fa.ret10 / (fa.vol20*np.sqrt(10))
    fa["share"] = np.where(fa.ret10 < 0, fa.worst/fa.ret10, np.nan)
    out = {}
    # offsets robustness, all fa days (down or not), h5
    res = {}
    for col in ["worst_z", "depth_z"]:
        for h in (5, 10):
            for off in range(h if h == 5 else 5):
                g = fa[(fa["pos"] - off) % h == 0].dropna(subset=[col, f"x{h}"])
                sl = stats.linregress(g[col], g[f"x{h}"])
                res[f"{col} h{h} off{off}"] = [len(g), sl.slope, sl.slope/sl.stderr]
    out["all fa: n, slope, t by grid offset"] = pd.DataFrame(res, index=["n", "slope", "t"]).T
    # quartiles worst_z on all fa days, h5 grid offset 0
    g = fa[fa["pos"] % 5 == 0].dropna(subset=["x5", "worst_z"])
    q = pd.qcut(g.worst_z, 4, labels=False)
    out["all fa worst_z quartiles h5"] = g.groupby(q).agg(n=("x5", "size"), lo=("worst_z", "min"), hi=("worst_z", "max"), mean_x5=("x5", "mean"), pos=("x5", lambda s: (s > 0).mean()))
    # share within deep falls only (depth_z below median)
    gd = g[g.ret10 < 0]
    med = gd.depth_z.median()
    for lab, s in [("deep", gd[gd.depth_z <= med]), ("shallow", gd[gd.depth_z > med])]:
        sl = stats.linregress(s.share, s.x5)
        out[f"share slope in {lab} falls h5"] = f"n {len(s)}, slope {sl.slope:.4f}, t {sl.slope/sl.stderr:.2f}, mean x5 {s.x5.mean():.4f}"
    # age of worst day: recent burst vs old
    g2 = fa[fa["pos"] % 5 == 0].dropna(subset=["x5"])
    g2 = g2[g2.worst_z < -1.5]
    out["big burst h5 by age of worst day"] = g2.groupby(pd.cut(g2.age_worst, [-1, 1, 4, 9]))["x5"].agg(["size", "mean"])
    out["worst_z<-1.5 h5 by coin"] = g2.groupby("coin")["x5"].agg(["size", "mean"])
    out["worst_z<-1.5 h5 by window"] = g2.groupby("win")["x5"].agg(["size", "mean"])
    return out
