def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [3, 5, 10, 20]
    for coin, wins in data["bars"].items():
        allfw = {h: [] for h in H}
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=30).std()
            push3 = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
            run20 = (c / c.shift(20) - 1) / (sd * np.sqrt(20))
            run60 = (c / c.shift(60) - 1) / (sd * np.sqrt(60))
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "push3": push3, "run20": run20, "run60": run60, "ra": ra})
            for h in H:
                fw = c.shift(-h) / c - 1
                f["fw%d" % h] = fw
                f["grid%d" % h] = (f["pos"] % h == 0)
                allfw[h].append(fw[f["grid%d" % h]].dropna())
            frames.append(f)
        df = pd.concat(frames)
        for h in H:
            drift = pd.concat(allfw[h]).mean()
            df["ex%d" % h] = df["fw%d" % h] - drift
        rows.append(df)
    d = pd.concat(rows)
    d = d[d["ra"]].dropna(subset=["push3", "run20"])
    out = {}
    out["ra bars by coin"] = d.groupby("coin").size()
    res = []
    for h in H:
        g = d[d["grid%d" % h]].dropna(subset=["ex%d" % h])
        for name, col in [("push3", "push3"), ("run20", "run20"), ("run60", "run60")]:
            gg = g.dropna(subset=[col])
            if len(gg) < 10: continue
            q = pd.qcut(gg[col], 4, labels=False, duplicates="drop")
            for k, s in gg.groupby(q):
                x = s["ex%d" % h]
                res.append({"h": h, "var": name, "q": k, "n": len(x), "lo": s[col].min(),
                            "mean_ex%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
            sl = stats.linregress(gg[col], gg["ex%d" % h])
            res.append({"h": h, "var": name, "q": "slope", "n": len(gg), "lo": np.nan,
                        "mean_ex%": 100 * sl.slope, "t": sl.slope / sl.stderr})
    out["quartiles"] = pd.DataFrame(res)
    # the situation: both >=2
    s2 = []
    for h in H:
        g = d[d["grid%d" % h]].dropna(subset=["ex%d" % h])
        for lab, m in [("both>=2", (g.push3 >= 2) & (g.run20 >= 2)), ("push3>=2 run20<2", (g.push3 >= 2) & (g.run20 < 2)),
                       ("push3<2 run20>=2", (g.push3 < 2) & (g.run20 >= 2)), ("push3<=-1", g.push3 <= -1), ("all ra", g.push3 > -99)]:
            x = g.loc[m, "ex%d" % h]
            s2.append({"h": h, "set": lab, "n": len(x), "mean_ex%": 100 * x.mean(),
                       "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out["situations"] = pd.DataFrame(s2)
    g = d[d["grid5"]].dropna(subset=["ex5"])
    out["push3 slope h5 by coin"] = g.groupby("coin").apply(lambda s: pd.Series({"n": len(s), "mean_ex%": 100 * s.ex5.mean(),
        "slope": stats.linregress(s.push3, s.ex5).slope if len(s) > 5 else np.nan}))
    out["by year h10"] = d[d["grid10"]].dropna(subset=["ex10"]).groupby("year").apply(lambda s: pd.Series({"n": len(s),
        "mean_ex%": 100 * s.ex10.mean(), "corr_push3": s.ex10.corr(s.push3), "corr_run20": s.ex10.corr(s.run20)}))
    return out
