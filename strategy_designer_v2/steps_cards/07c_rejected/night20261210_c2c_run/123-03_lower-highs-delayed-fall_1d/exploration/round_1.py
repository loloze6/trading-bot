def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            h = b["high"].values; c = b["close"].values
            n = len(b)
            run = np.zeros(n, dtype=int)
            for i in range(1, n):
                run[i] = run[i-1] + 1 if h[i] < h[i-1] else 0
            # higher-or-equal-high run
            up = np.zeros(n, dtype=int)
            for i in range(1, n):
                up[i] = up[i-1] + 1 if h[i] >= h[i-1] else 0
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            r1d = np.full(n, np.nan)
            for i in range(n):
                rec = {"coin": coin, "w": w, "pos": i, "fa": fa[i], "run": run[i], "up": up[i],
                       "year": pd.Timestamp(b["timestamp"].iloc[i]).year}
                for hh in (1, 2, 3, 5, 7, 10, 14):
                    rec[f"r{hh}"] = c[i+hh]/c[i]-1 if i+hh < n else np.nan
                rec["r1to7"] = c[i+7]/c[i+1]-1 if i+7 < n else np.nan
                # prior 5-day return
                rec["p5"] = c[i]/c[i-5]-1 if i >= 5 else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    # drift over all windows per coin
    fad = d[d.fa]
    out["fa coin-days"] = int(len(fad))
    def bucket(r):
        return "0" if r == 0 else ("1" if r == 1 else ("2" if r == 2 else ("3-4" if r <= 4 else "5+")))
    fad = fad.assign(b=fad.run.map(bucket))
    # overlapping descriptive means (by run bucket)
    g = fad.groupby("b")[["r1", "r3", "r5", "r7", "r10", "r14", "r1to7"]].mean() * 100
    g["n"] = fad.groupby("b").size()
    out["FA: mean fwd ret % by lower-high run (overlapping)"] = g.round(2)
    # non-overlapping, 7-day grid
    res = []
    for hz in (1, 3, 7, 14):
        s = fad[(fad.pos % hz) == 0].dropna(subset=[f"r{hz}"])
        for bb, gg in s.groupby("b"):
            x = gg[f"r{hz}"]
            res.append({"h": hz, "b": bb, "n": len(x), "mean%": x.mean()*100,
                        "t": x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out["FA non-overlap by run bucket"] = pd.DataFrame(res).round(3)
    # correlation run vs fwd on non-overlap 7-grid
    s = fad[(fad.pos % 7) == 0].dropna(subset=["r7"])
    out["spearman run vs r7 (7grid)"] = str(stats.spearmanr(s.run, s.r7))
    s1 = fad[(fad.pos % 3) == 0].dropna(subset=["r3"])
    out["spearman run vs r3 (3grid)"] = str(stats.spearmanr(s1.run, s1.r3))
    # by coin
    fad2 = fad.dropna(subset=["r7"])
    gc = fad2.groupby(["coin", fad2.run >= 2])["r7"].agg(["mean", "count"])
    gc["mean"] *= 100
    out["by coin, run>=2, r7 overlapping"] = gc.round(2)
    gy = fad2.groupby(["year", fad2.run >= 2])["r7"].agg(["mean", "count"])
    gy["mean"] *= 100
    out["by year, run>=2, r7"] = gy.round(2)
    # higher-high runs
    fad3 = fad.assign(ub=fad.up.clip(upper=4))
    gu = fad3.groupby("ub")[["r1", "r3", "r7", "r14"]].mean()*100
    gu["n"] = fad3.groupby("ub").size()
    out["FA by higher/equal-high run"] = gu.round(2)
    # interaction: run x prior 5d return
    fad4 = fad.dropna(subset=["p5", "r7"]).copy()
    fad4["p5q"] = pd.qcut(fad4.p5, 3, labels=["deep", "mid", "up"])
    gi = fad4.groupby(["p5q", fad4.run >= 2])["r7"].agg(["mean", "count"])
    gi["mean"] *= 100
    out["run>=2 x prior5d tercile, r7"] = gi.round(2)
    return out
