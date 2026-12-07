def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [5, 10, 20]
    rows = []
    for coin, wins in data["bars"].items():
        allfw = {h: [] for h in H}
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=30).std()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "push3": (c / c.shift(3) - 1) / (sd * np.sqrt(3)),
                              "run20": (c / c.shift(20) - 1) / (sd * np.sqrt(20)),
                              "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")})
            for h in H:
                fw = c.shift(-h) / c - 1
                f["fw%d" % h] = fw
                f["g%d" % h] = f["pos"] % h == 0
                allfw[h].append(fw[f["g%d" % h]].dropna())
            frames.append(f)
        df = pd.concat(frames)
        for h in H:
            dr = pd.concat(allfw[h])
            df["ex%d" % h] = df["fw%d" % h] - dr.mean()
            df["usd%d" % h] = dr.std()
        rows.append(df)
    d = pd.concat(rows)
    d = d[d["ra"]].dropna(subset=["push3", "run20"])
    out = {}
    def tday(s, col):
        x = s.groupby("day")[col].sum()
        n = s.groupby("day").size()
        m = s[col].mean()
        dev = (s[col] - m).groupby(s["day"]).sum()
        G = len(x)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / len(s) if G > 1 else np.nan
        return m / se, G
    res = []
    for h in H:
        g = d[d["g%d" % h]].dropna(subset=["ex%d" % h]).copy()
        g["str"] = g["ex%d" % h] / g["usd%d" % h]
        for lab, m in [("push3>0", g.push3 > 0), ("push3>1", g.push3 > 1), ("push3>0 run20<1", (g.push3 > 0) & (g.run20 < 1)),
                       ("push3>0 run20>=1", (g.push3 > 0) & (g.run20 >= 1)), ("push3<=0", g.push3 <= 0), ("all", g.push3 > -99)]:
            s = g[m]
            if len(s) < 3: continue
            t, G = tday(s, "ex%d" % h)
            res.append({"h": h, "set": lab, "n": len(s), "days": G, "mean_ex%": 100 * s["ex%d" % h].mean(),
                        "strength": s["str"].mean(), "t_day": t})
        sl = stats.linregress(g.push3, g["ex%d" % h])
        res.append({"h": h, "set": "slope push3", "n": len(g), "mean_ex%": 100 * sl.slope, "t_day": sl.slope / sl.stderr})
        X = np.column_stack([np.ones(len(g)), g.push3, g.run20])
        beta, *_ = np.linalg.lstsq(X, g["ex%d" % h].values, rcond=None)
        e = g["ex%d" % h].values - X @ beta
        cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(g) - 3)
        res.append({"h": h, "set": "multi push3", "mean_ex%": 100 * beta[1], "t_day": beta[1] / np.sqrt(cov[1, 1])})
        res.append({"h": h, "set": "multi run20", "mean_ex%": 100 * beta[2], "t_day": beta[2] / np.sqrt(cov[2, 2])})
    out["sets"] = pd.DataFrame(res)
    g = d[d["g10"]].dropna(subset=["ex10"])
    out["push3>0 h10 by coin"] = g[g.push3 > 0].groupby("coin").apply(lambda s: pd.Series({"n": len(s), "mean_ex%": 100 * s.ex10.mean()}))
    out["push3>0 h10 by year"] = g[g.push3 > 0].groupby("year").apply(lambda s: pd.Series({"n": len(s), "mean_ex%": 100 * s.ex10.mean()}))
    out["slope push3 h10 by year"] = g.groupby("year").apply(lambda s: pd.Series({"n": len(s), "slope": stats.linregress(s.push3, s.ex10).slope if len(s) > 4 else np.nan}))
    return out
