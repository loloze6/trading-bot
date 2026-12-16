def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r1 = c.pct_change()
            vr = v / v.shift(1).rolling(30).mean()
            b["lvr"] = np.log(vr); b["up"] = r1 > 0; b["r1"] = r1
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = np.arange(len(b))
            for h in (1, 2, 3):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["win"] = w
            b["wn"] = int(str(w).lstrip("w"))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b[["coin", "win", "wn", "pos", "rc", "lvr", "up", "r1", "f1", "f2", "f3", "day"]])
    df = pd.concat(rows, ignore_index=True)

    def dt(x, col="ex"):
        n = len(x)
        if n < 3:
            return np.nan, np.nan, 0
        m = x[col].mean()
        dev = (x[col] - m).groupby(x["day"]).sum()
        k = len(dev)
        se = np.sqrt((dev**2).sum() * k / (k - 1)) / n
        return m, m / se, k

    out = {}
    res = []; half = []; grade = []
    for h in (1, 2, 3):
        g = df[df["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        u = g[g["rc"] & g["up"]].dropna(subset=["ex", "lvr"]).copy()
        u["q"] = pd.qcut(u["lvr"], 3, labels=["T1thin", "T2", "T3heavy"])
        for k, gg in u.groupby("q"):
            m, t, kd = dt(gg)
            res.append({"h": h, "grp": str(k), "n": len(gg), "days": kd, "mean_ex%": m*100, "t_day": t,
                        "total%": gg[f"f{h}"].mean()*100, "lvr_mean": gg["lvr"].mean()})
        thin = u[u["lvr"] < 0]
        # graded within thin: regression of ex on lvr
        if len(thin) > 10:
            lr = stats.linregress(thin["lvr"], thin["ex"])
            grade.append({"h": h, "set": "thin only", "n": len(thin), "slope%_per_logvr": lr.slope*100, "t": lr.slope/lr.stderr})
        lr = stats.linregress(u["lvr"], u["ex"])
        grade.append({"h": h, "set": "all up days", "n": len(u), "slope%_per_logvr": lr.slope*100, "t": lr.slope/lr.stderr})
        t1 = u[u["q"] == "T1thin"]
        for nm, gg in (("w1-9", t1[t1["wn"] <= 9]), ("w10-18", t1[t1["wn"] >= 10])):
            m, t, kd = dt(gg)
            half.append({"h": h, "half": nm, "n": len(gg), "days": kd, "mean_ex%": m*100, "t_day": t})
        # down days in rc for comparison
        d = g[g["rc"] & ~g["up"]].dropna(subset=["ex"])
        m, t, kd = dt(d)
        res.append({"h": h, "grp": "downdays", "n": len(d), "days": kd, "mean_ex%": m*100, "t_day": t,
                    "total%": d[f"f{h}"].mean()*100, "lvr_mean": d["lvr"].mean()})
    out["terciles_daygrouped"] = pd.DataFrame(res)
    out["grading"] = pd.DataFrame(grade)
    out["thinnest_tercile_by_half"] = pd.DataFrame(half)
    return out
