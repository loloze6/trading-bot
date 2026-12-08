def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    agecol = "debug_info.components.fall_age.last_history_value"
    hs = [5, 10, 20]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in hs:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rr) if rr else np.nan
    res = {}
    for h in hs:
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                n = len(c)
                cs = pd.Series(c)
                p5 = cs.pct_change(5).values
                p10 = cs.pct_change(10).values
                p20 = cs.pct_change(20).values
                for i in range(0, n - h, h):
                    if b.loc[i, "regime_trend"] != "falling":
                        continue
                    a = b[agecol].iloc[i] if agecol in b else np.nan
                    if pd.isna(a):
                        continue
                    rows.append({"coin": coin, "age": -a, "p5": p5[i], "p10": p10[i], "p20": p20[i],
                                 "agit": b.loc[i, "regime_agitation"],
                                 "x": c[i + h] / c[i] - 1 - drift[(coin, h)],
                                 "day": pd.Timestamp(b.loc[i, "timestamp"]).floor("D")})
        df = pd.DataFrame(rows)
        res[h] = df
        df["young"] = np.where(df["age"] < 60, "young<60", "old>=60")
        g = df.groupby("young")
        out[f"h{h} young/old"] = pd.DataFrame({"n": g.size(), "x mean": g["x"].mean(),
            "x t": g["x"].apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))))})
        # bounce gradient: slope of x on past return, by young/old
        tab = {}
        for lbl, d in df.groupby("young"):
            for pc in ["p5", "p10", "p20"]:
                dd = d.dropna(subset=[pc, "x"])
                if len(dd) > 10:
                    sl = stats.linregress(dd[pc], dd["x"])
                    tab[(lbl, pc)] = {"n": len(dd), "slope": sl.slope, "t": sl.slope / sl.stderr}
        dd = df.dropna(subset=["p10", "x"])
        for pc in ["p5", "p10", "p20"]:
            dd = df.dropna(subset=[pc, "x"])
            sl = stats.linregress(dd[pc], dd["x"])
            tab[("all", pc)] = {"n": len(dd), "slope": sl.slope, "t": sl.slope / sl.stderr}
        out[f"h{h} slope x on past return"] = pd.DataFrame(tab).T
        # past-return quintile table, all falling
        d = df.dropna(subset=["p10"]).copy()
        d["q"] = pd.qcut(d["p10"], 4, labels=False)
        g = d.groupby("q")
        out[f"h{h} by past10 quartile"] = pd.DataFrame({"n": g.size(), "p10 mean": g["p10"].mean(), "x mean": g["x"].mean(),
            "x t": g["x"].apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))))})
        # by coin: slope x on p10
        cc = {}
        for coin, d2 in d.groupby("coin"):
            if len(d2) > 8:
                sl = stats.linregress(d2["p10"], d2["x"])
                cc[coin] = {"n": len(d2), "slope": sl.slope, "t": sl.slope / sl.stderr}
        out[f"h{h} by coin slope on p10"] = pd.DataFrame(cc).T
        # by agitation
        ag = {}
        for a_, d2 in d.groupby("agit"):
            if len(d2) > 8:
                sl = stats.linregress(d2["p10"], d2["x"])
                ag[a_] = {"n": len(d2), "slope": sl.slope, "t": sl.slope / sl.stderr, "x mean": d2["x"].mean()}
        out[f"h{h} by agitation slope on p10"] = pd.DataFrame(ag).T
    return out
